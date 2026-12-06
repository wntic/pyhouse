---
name: ops-ci-pipeline
description: Use when writing or changing a repository's CI pipeline — which jobs run on a branch, a merge request and a release tag, what the pipeline publishes and when, a vulnerability or secret scan that gates it, the tool images and runners its jobs use, a shared pipeline template several repositories include, or restructuring a pipeline — in a repository of any language. Owns a release published only from a release tag only those allowed to release can create, branches that check and publish nothing, a release built once and published only after every check on its own commit, a gate that tells a finding from a tool failure, no failure hidden, pinned tool images, credentials kept off command lines, history scanned for secrets, every check ported when a pipeline is restructured, and a shared template consumed at a fixed version through declared seams. The job that deploys a release is `ops-deploy`; the package it installs is `ops-deploy-package`; what goes inside the image is the ecosystem's image skill. - Also when asked to add CI, set up GitLab CI or GitHub Actions, build and push an image in CI, add a CVE scan or SBOM, add secret detection, speed up or simplify a pipeline, move jobs into a shared template, bump a template version, or why a release tag published nothing.
---

# Ops — CI Pipeline

What a repository's pipeline runs, on which refs, and what it lets out. The pipeline is the gate a change
passes and the only road an artifact takes to where others pull it from, so each rule here is about what
reaches that road and what is kept off it. Deploying a published release is a step of its own, in
`ops-deploy`.

## When to use vs. neighbours

- The job that installs a release into an environment, its gate, its rollout and the secrets it writes →
  `ops-deploy`.
- The deployment package itself — its version, its defaults, its publishing → `ops-deploy-package`.
- What goes inside the image — its stages, its user, its build context, and what the build does with
  the build secret this pipeline hands it (rule 8) → the ecosystem's image skill; for a Python program, for example, `python-container-image`, in the
  `pyhouse-universal` plugin. This skill decides when the image is built and where it goes.
- What a version number promises and which change moves it → the ecosystem's versioning rules; for a
  Python distribution, `python-versioning`. Cutting the release commit and tag → `/release`, in the
  `pyhouse-git` plugin. The pipeline only reads the tag.
- How a change reaches the mainline and which branches exist → `git-branching`, in the `pyhouse-git`
  plugin.
- What the program exposes to the platform it runs on — metrics, alerts, bounds → `ops-platform-contract`.

## Template — GitLab CI, buildah, syft and grype

One runnable image built from the repository root. `<…>` marks what the project fills in once. A
repository that publishes a package rather than an image — a library, a tool on a package index — keeps
the workflow, `check` and the version check; its `build` builds the distribution and publishes it to the
index on the tag, and the image, its scan and the registry login go.

```yaml
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      when: never
    - if: $CI_COMMIT_TAG =~ /^v\d+\.\d+\.\d+$/
    - if: $CI_COMMIT_TAG
      when: never
    - if: $CI_COMMIT_BRANCH

stages: [check, build, deploy]

check:
  stage: check
  image: <the toolchain image, pinned>
  interruptible: true
  script:
    - <the one command that runs every check a change must pass>

build:
  stage: build
  image: <an image carrying buildah, syft and grype, pinned (rule 7)>
  needs: [check]
  interruptible: true
  rules:
    - if: $CI_COMMIT_TAG
      variables: {PUBLISH: "true"}
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
      variables: {PUBLISH: "false"}
  variables:
    STORAGE_DRIVER: vfs
    BUILDAH_ISOLATION: chroot
    FAIL_ON: high
  script:
    - |
      VERSION="$(<print the version the source declares>)"
      [ -n "$VERSION" ] || { echo "ERROR: the source declares no version"; exit 1; }
      if [ "$PUBLISH" = true ]; then
        [ "$CI_COMMIT_REF_PROTECTED" = true ] || { echo "ERROR: tag $CI_COMMIT_TAG is not protected; nothing is published"; exit 1; }
        [ "$CI_COMMIT_TAG" = "v$VERSION" ] || { echo "ERROR: tag $CI_COMMIT_TAG is not v$VERSION"; exit 1; }
        TAG="$CI_COMMIT_TAG"
      else
        TAG="check-$CI_COMMIT_SHORT_SHA"
      fi
      buildah build --pull-always -t "localhost/myapp:$TAG" .
      buildah push "localhost/myapp:$TAG" "oci-archive:image.tar"
      syft "oci-archive:image.tar" -o "cyclonedx-json=sbom.cdx.json"
      grype "sbom:sbom.cdx.json" -o json --file grype-all.json
      rc=0
      grype "sbom:sbom.cdx.json" --only-fixed --fail-on "$FAIL_ON" || rc=$?
      case "$rc" in
        0) ;;
        2) echo "ERROR: a fixable vulnerability at or above $FAIL_ON; nothing is published"; exit 2 ;;
        *) echo "ERROR: grype exited $rc, a scanner failure, not a scan result"; exit "$rc" ;;
      esac
      if [ "$PUBLISH" = true ]; then
        printf '%s' "$CI_REGISTRY_PASSWORD" | buildah login -u "$CI_REGISTRY_USER" --password-stdin "$CI_REGISTRY"
        buildah push "localhost/myapp:$TAG" "docker://$CI_REGISTRY_IMAGE:$TAG"
      fi
  after_script:
    - rm -f image.tar
  artifacts:
    when: always
    expire_in: 30 days
    paths: [sbom.cdx.json, grype-all.json]
    reports:
      cyclonedx: [sbom.cdx.json]
```

The workflow runs one pipeline per branch push and one per release tag, and none for a merge request
(its branch pipeline already ran) or for any other tag. `check` runs on both, and `build` needs it, so a
tag publishes only after its own commit passed (rule 3). On the mainline `build` builds and scans the
release image without publishing it, so a failure the tag would hit shows up before the tag spends a
version (rule 2). The version is read on every build, so a command that cannot read it fails on the
mainline rather than first on the tag; it reads where the source declares it — the project file, a
`VERSION` file — and never the tag. A tag publishes only if it is protected, so only those allowed to
release can create it (rule 1), and only if it names that version. `vfs` and `chroot` let buildah run in an unprivileged
job container with no overlay mounts and no user namespaces (rule 9). The full report is written
first and is not a gate; the gate's exit code 2 is grype's documented "at or above the threshold", and
any other non-zero code is the scanner failing (rule 5). grype refuses a vulnerability database past
its age limit by default, and nothing here turns that off. No public image carries buildah, syft and
grype together; the team builds one and pushes it before this pipeline lands (rule 7), and no job
downloads a tool while it runs.

Several registries each receive the same local image (rule 4). A build-time credential reaches the
build as a build secret (`--secret id=…,env=…`), never a build argument (rule 8). The scan of the history
for committed secrets (rule 10) is a job of its own in `check`, with `GIT_DEPTH: 0`, since GitLab clones
only the latest commits by default.

## Other bindings

- **GitHub Actions.** A workflow `on: push` with `tags: ['v*.*.*']` and `branches`; `needs:` between jobs;
  the registry login takes `--password-stdin` from a secret; `concurrency` and `cancel-in-progress` take
  the place of `interruptible`. Every rule is unchanged.
- **BuildKit or Docker instead of buildah.** Rootless BuildKit builds unprivileged, `--output type=oci`
  gives the archive the scanner reads, and the push happens only after the gate. A daemon socket mounted
  into the job gives the job root on the runner's host, unprivileged settings or not.
- **Trivy instead of syft and grype.** `--exit-code` sets the code findings return; choose one no
  failure of the tool uses, and branch on it as the template does.
- **A shared template.** GitLab: `include: [{project: <group>/<templates>, ref: v<X.Y.Z>, file: <path>}]`,
  values as variables with defaults, a hook as a hidden job the template splices in with `!reference`.
  CI/CD components with `spec:inputs` declare typed inputs that a consumer cannot override by accident.
  GitHub: a reusable workflow or composite action pinned to a tag or commit SHA.

## Rules

### What runs, and what is published

1. **Only a release tag publishes the application's artifact, and the artifact's version is that tag.**
   A release tag is one only those allowed to release can create, and the pipeline refuses to publish
   from any other. A deployment package versioned apart from the application is published from the
   mainline instead (`ops-deploy-package`). Every other tag, and every branch, publishes nothing a
   deployment could pull.
2. **Everything that can fail the release build runs before the tag is cut.** The release build and its
   gate run on the mainline, on the same definition with publishing switched off. A failure seen first on
   the tag spends a version number to discover it.
3. **A release is published only from a commit that passed the checks.** Either the tag pipeline runs
   the checks itself, or it refuses a commit whose checks did not pass, or it promotes the artifact that
   was built and tested from that same commit. A tag pipeline that skips the checks because the commit
   "already passed on the branch" enforces nothing.
4. **An artifact leaves the pipeline only after every check on it has passed.** A release is built once, and every
   registry and environment receives the same bytes. It is never rebuilt per registry, which with a base
   image pulled fresh can publish two different images under one tag. This agrees with the image skill's
   rule that the image the tests passed is the one every environment receives.
5. **A gate tells pass, violation and tool failure apart, and a tool failure is a failure.** A scanner that
   crashed, or ran against missing or stale reference data, has not found nothing. The full report
   is kept with the build, beside the build's bill of materials.
6. **No failure is hidden.** `|| true`, or an exit code nothing checks, turns a crashed tool and a real
   finding alike into green. A step meant only to report says so, and still fails when the tool itself
   fails. Each required input is checked on its own and named when missing: `[ -n "$A" ] && [ -n "$B" ]`
   does not stop a job, since errexit ignores a failure left of `&&`. A missing value never becomes an
   empty one silently. A required job is never gated by a condition that removes it without an error,
   such as a file-exists or changed-files rule: a missing build file must fail the build, not skip it.

### Tools, runners, credentials

7. **Every tool a job runs is a pinned version — from the team's own registry where it has one —**
   named once, in one setting, so an upgrade is one reviewed change. An image the pipeline refers to exists under that
   reference before the pipeline that refers to it lands.
8. **A credential reaches a tool through stdin or a secret mount, never through an argument, a layer or a
   log line.** Debug output never prints a secret, nor its hash or length.
9. **An image is built unprivileged, in the modes the runner supports.** A job that needs a particular
   place, such as one that must reach a private network, names it rather than taking
   whatever runner is free.
10. **Every change is scanned for committed secrets across the history, and a new finding fails the
    pipeline.** Findings already reviewed are listed in the scanner's allowlist, so a new one is not lost
    among them. A secret that reached the history is rotated, since renaming or emptying the file
    leaves it in every earlier commit. The ignore rule for a file of secrets exists before the first
    commit.

### Changing a pipeline

11. **When a pipeline is restructured, every check it ran is ported, or its removal is recorded with what
    now guards that property.** A check that disappears in a rewrite stops guarding whatever it guarded,
    with nothing to say so. A test of the pipeline's own invariants is changed to the new shape, never
    deleted.
12. **Configuration is checked by running it — a lint, a render, a dry run — never by a test that
    restates its text.** A test that compares a configuration file with a copy of its own lines fails
    only when someone edits that file, never when the code breaks. Where a configuration is the one
    guard of a silent mistake, the test compares the two sources that must agree — the program's
    settings against the deployment's values, the metric an alert reads against the one the program
    exposes — rather than restating one of them.

### Where several repositories share one pipeline

13. **Policy that is the same across repositories is defined once, in a shared template, and a repository
    supplies only values and a hook.** The repository gives its name, platforms, destinations and build
    arguments, plus a hook for what only it knows, such as reading its version. It never copies or
    overrides the shared steps: a copy keeps none of what the template gains later, such as a scan
    added after the copy was made. A need the seams
    cannot meet becomes a new seam in the template.
14. **A shared template is consumed at an immutable version, and moving it is a reviewed change in the
    consumer.** Its tag is cut only on a commit that has landed, and never moved. A change that can stop a consumer's
    pipeline from starting, or changes which pipelines run, is a major version. A change is tried on one
    real consumer before it is tagged. A consumer that patches around a feature the template lacks is
    pinned behind a version that has it.
15. **Every setting a template declares is one its steps read.** A setting nothing reads tells the
    consumer it controls something it does not.

## Hard stops

- Asked for the job that deploys a release, or the secrets a deploy writes → stop, use `ops-deploy`.
- Asked to write or change a deployment package — a chart, its values, its publishing → stop, use
  `ops-deploy-package`.
- Asked what goes inside the image — its base, its stages, its user → stop, use the ecosystem's image
  skill.
- Asked to choose the next version or cut the tag → stop; that is the project's release step —
  `/release`, in the `pyhouse-git` plugin, where it is installed — and the pipeline only checks the tag
  against the declared version.
