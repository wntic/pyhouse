---
name: ops-deploy
description: Use when writing or changing the job that installs a release into an environment — its trigger and gate, which package and artifact versions it installs, the values each environment gets, the runtime secrets it writes, how it validates before applying, waits for the rollout and rolls back — in a repository of any language. Owns a deploy started deliberately, only once that release's artifact exists, exact package and artifact versions, the package rendered with the environment's real values and validated against the target before anything is applied, a rollout waited on and reverted within a deadline shorter than the job's, nothing created silently, the target's identity verified, secrets written atomically from one source and refused when one is missing, and nothing the service needs made by hand. Building and publishing the artifact is `ops-ci-pipeline`; writing the package is `ops-deploy-package`. - Also when asked for a deploy job, a helm upgrade in CI, a manual deploy button, continuous deployment to production, creating Kubernetes Secrets from CI variables, a rollback, why a deploy hangs or leaves a release pending, or values per environment.
---

# Ops — Deploy

The step that takes one published release and makes it what an environment runs. It is the one job in the
pipeline that changes something people depend on, so it starts only when someone means it to, proves
what it will apply before applying it, and leaves the environment either on the new release or back on
the old one.

## When to use vs. neighbours

- Building, scanning and publishing the artifact the deploy installs → `ops-ci-pipeline`.
- The package the deploy installs — its version, its defaults, its schema, its publishing →
  `ops-deploy-package`.
- When a schema migration runs and what makes it safe while two releases run at once → the store's
  migration rules; for a Python service, `persistence` rule 19, in the `pyhouse-universal` plugin.
- What the service owes the platform once it runs — its bounds, metrics, alerts, its identities in a
  store → `ops-platform-contract`.
- What the program reads from its environment, and which settings carry a secret → the ecosystem's
  settings rules; for a Python service, `python-settings`.

## Template — GitLab CI, Helm 4 and kubectl

The service's own repository deploys it to one environment, from the chart it keeps beside the code
(`ops-deploy-package`); the kubeconfig is a protected file variable that carries the cluster's CA and
the deployer's token. `<…>` marks what the project fills in once.

```yaml
deploy-production:
  stage: deploy
  image: <an image carrying helm 4 and kubectl, pinned>
  needs: [build]
  rules:
    - if: $CI_COMMIT_TAG =~ /^v\d+\.\d+\.\d+$/
      when: manual
  environment:
    name: production
  resource_group: production
  interruptible: false
  timeout: 30m
  variables:
    NAMESPACE: myapp
    CHART: deploy/myapp
    VALUES: deploy/values-production.yaml
  before_script:
    - |
      missing=""
      for var in KUBECONFIG MYAPP_DATABASE_PASSWORD; do   # the kubeconfig, then every variable a runtime secret is written from
        [ -n "$(printenv "$var")" ] || missing="$missing $var"
      done
      [ -z "$missing" ] || { echo "ERROR: unset or empty:$missing"; exit 1; }
  script:
    - helm template myapp "$CHART" --no-hooks --namespace "$NAMESPACE" --values "$VALUES" --set image.repository="$CI_REGISTRY_IMAGE" --set image.tag="$CI_COMMIT_TAG" > rendered.yaml
    - kubectl apply --dry-run=server --namespace "$NAMESPACE" -f rendered.yaml
    - |
      dir="$(mktemp -d)"
      printf '%s' "$MYAPP_DATABASE_PASSWORD" > "$dir/database-password"   # one line per variable above, named for the key the chart reads
      kubectl create secret generic myapp-credentials --namespace "$NAMESPACE" --from-file="$dir" --dry-run=client -o yaml | kubectl apply -f -
      rm -rf "$dir"
    - helm upgrade myapp "$CHART" --install --namespace "$NAMESPACE" --values "$VALUES" --set image.repository="$CI_REGISTRY_IMAGE" --set image.tag="$CI_COMMIT_TAG" --wait=watcher --rollback-on-failure --timeout 10m
  after_script:
    - |
      if [ "$CI_JOB_STATUS" = failed ]; then
        kubectl get events --namespace "$NAMESPACE" --sort-by=.lastTimestamp | tail -n 50
        kubectl get pods --namespace "$NAMESPACE" -o wide
      fi
```

The job appears only on a release tag and only after `build` has published that tag's image, and it
installs the image repository and tag `build` pushed. It runs when someone presses it, so the tag
pipeline reads blocked until then and failed if the deploy fails. `resource_group` queues a second
deploy behind the first, and `interruptible: false` keeps a newer pipeline from cancelling one halfway.
Every required variable is checked before anything is touched (rule 6). The rendered manifests go to
the API server as a dry run first, which catches what a lint never sees: unknown fields, an invalid
probe, an admission refusal (rule 3). Hooks are left out of the dry run: Helm deletes and recreates a
hook, while a dry run compares it with the last one left in the namespace and refuses a Job whose
template changed. The secret step exists only where the service reads a secret; its values go through
files in a fresh temporary directory, never through `--from-literal`, and are applied in one
create-or-replace (rule 6); its file names are the keys the chart reads. The namespace is not created:
a missing one fails the dry run (rule 4). `--rollback-on-failure` waits for the rollout and restores the
previous revision if it fails. Helm waits up to `--timeout` for the upgrade and again for the rollback,
so the job's 30 minutes cover both and the steps before them; a job killed before the rollback finishes
leaves the release stuck mid-upgrade (rule 2). After a rollback the failed pods are gone, and the events
and pod list are what is left to read. Where the cluster is reachable only from particular runners, the
job names them (`ops-ci-pipeline` rule 9).

`values-production.yaml` sits beside the job and holds everything that is true of this environment and
not of the chart: hosts, replicas, resources, placement, the names of the secrets it reads (rules 7 and
8). A second environment is a second job with its own `environment`, `resource_group` and values file.

## Other bindings

- **A chart published to a registry.** `CHART` is `oci://<chart registry>/<path>/myapp`,
  `CHART_VERSION` names the version this release needs, both helm commands pass `--version
  "$CHART_VERSION"` (rule 10), and `before_script` logs in with `helm registry login … --password-stdin`
  after checking the registry's variables with the others.
- **GitHub Actions.** A job in a GitHub `environment` with required reviewers is the manual gate;
  `concurrency: {group: production, cancel-in-progress: false}` takes the place of `resource_group` and
  `interruptible`. The script is unchanged.
- **A pull-based controller (Argo CD, Flux).** The deploy job becomes a commit that moves the release's
  image tag and chart version in the environment's repository. The controller applies it, waits and
  reports. The validation, the exact versions and the secret rules move to that repository's pipeline
  unchanged. Secrets come from an operator that syncs them from the store, never from the job's own
  variables.
- **Helm 3.** `--atomic` in place of `--rollback-on-failure --wait=watcher`; everything else is the same.

## Rules

1. **A deploy is a deliberate step, offered only once the artifact for that exact release exists, and it
   installs that release by its version.** It never deploys a branch, `latest` or whatever a pipeline last
   built. A deploy job with no rule restricting where it runs deploys from every pipeline, and any
   branch's pipeline can then upgrade production from that branch.
2. **The deploy waits for the rollout, and reverts by itself when the rollout fails, within a deadline
   shorter than the job's own.** A job killed by its runner before the rollback finishes leaves the
   release half-upgraded and the next deploy blocked. On failure the job prints what the revert will
   destroy: the failed pods' events and states. An automatic revert puts the previous code back on
   whatever schema the release's migration left. That is safe only where every schema change is one the
   previous release still runs against, expanded first and contracted a release later. Where it is not,
   the service runs without an automatic revert, and says so beside the deploy.
3. **Before anything is applied, the exact package version is rendered with the environment's real
   values and validated against the target by the strongest check it offers.** For a cluster that is a
   server-side dry run, plus any checker the manifests need, such as one for alert rules. A lint against
   the package's own fake values does not see the environment's values, and a render alone passes what
   the server's schema or an admission rule still refuses.
4. **The deploy creates nothing it expects to find.** A namespace, a database or a shared secret that
   should exist and does not is a failure that names it, never something the job quietly makes empty.
   A step that does create something creates it before anything is put inside it.
5. **The deploy verifies who it is talking to.** The connection to the cluster's API, or any other
   target, checks the server's certificate against the CA it expects. Skipping the check hands the
   deploy's credentials to whoever answers.
6. **Runtime secrets have one source — a store outside the repository, or values encrypted in it —
   never plaintext in the repository, and the deploy writes them atomically.** Every value is checked
   before anything is written (`ops-ci-pipeline` rule 6). The secret is created or replaced in one
   operation, never deleted and then created: a pod that starts in between finds none, and a create that
   fails leaves none. Its values reach the tool through stdin or files only the job can read, never
   through arguments, which the runner's process table shows (`ops-ci-pipeline` rule 8). They never
   reach the package as values (`ops-deploy-package` rule 7): the deploy tool's stored release state
   shows `--set password=…` to any user who can read that namespace's secrets.
7. **A secret's name and keys, and any other name two repositories both write, are a contract defined in
   one place.** The job that writes the secret and the package that reads it change together. A key
   renamed on one side breaks the other with no error until the pod starts.
8. **Each environment's values live beside the job that deploys there, one file per environment.**
9. **Nothing the service needs at runtime exists only because someone made it by hand.** A secret, an
   endpoint, a role or a registration that a rebuilt environment would lack is written by a job, which
   converges to the same state however often it runs and fails rather than ignoring a real error.
10. **The deploy names the exact version of everything it installs, and moving one is a change in the
    deploying repository.** The service's own package, a third-party package, an operator and an
    installer script each carry a version. Where the package is versioned apart from the application,
    the release names the package version it needs, and rule 3's check is what catches a release that
    needs a setting that package version cannot carry.

## Hard stops

- Asked to build, scan or publish the artifact → stop, use `ops-ci-pipeline`.
- Asked to write the chart or package itself, or its publishing job → stop, use `ops-deploy-package`.
- Asked to provision what the service consumes — its database, its store's sizing, its monitoring →
  stop, use `ops-platform-contract` for what the service must state; the platform's own repository
  provisions it.
