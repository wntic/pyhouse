---
name: ops-deploy-package
description: Use when writing or changing the package a service is deployed from — a Helm chart or its equivalent, its version, its default values and their schema, the image reference it renders, the processes it starts, and how it is published — in a repository of any language. Owns a package version that records changes to the package while the deployed software's version is a required input with no default, a version bump no path to the mainline can skip, one source per package, defaults that describe no environment and a lint satisfied by a fixture that does not ship, values checked against a strict schema, every process the package starts held to the same security and placement, and secrets referenced by name only. The job that installs the package is `ops-deploy`; the image it runs is the ecosystem's image skill. - Also when asked to write a Helm chart, add values.schema.json, set appVersion, make image.tag required, publish a chart to a registry or ChartMuseum, move charts into one repository, add a lint values file, or why a chart rendered with an empty image tag.
---

# Ops — Deploy Package

The package an environment is deployed from: what it versions, what it requires, what it refuses, and how
a version of it becomes something a deploy can pin. A package is read by every deploy of every
environment, so what it takes for granted silently becomes true everywhere.

**Precondition — is the package published?** Most rules hold for any package. One depends on the
answer:

| Is the package… | If no, this does not apply |
|---|---|
| published to a registry and installed by its version, rather than from a path in the deploying repository | rule 2 — a package installed from a checkout has no released version to skip, and its version moves with the repository |

## When to use vs. neighbours

- The job that installs the package, the values each environment passes and the secrets it writes →
  `ops-deploy`.
- The image the package runs — its user, its stop signal, what is inside → the ecosystem's image skill;
  for a Python program, `python-container-image`, in the `pyhouse-universal` plugin.
- The pipeline that builds the application's artifact → `ops-ci-pipeline`; the job that publishes the
  package is described here.
- What a version number promises in general → the ecosystem's versioning rules; for a Python
  distribution, `python-versioning`.
- What the service owes the platform — bounds, metrics, alerts → `ops-platform-contract`.

## Template — Helm

The image reference and the files that make the package refuse to render without a version. `myapp` is
the chart's name and its directory; the chart's other templates use `{{ include "myapp.image" . }}`
wherever they name the image.

### `myapp/Chart.yaml`

```yaml
apiVersion: v2
name: myapp
description: <one line, what the service is>
type: application
# The chart's own version; the application's version reaches the chart as image.tag on every deploy.
version: 0.1.0
```

### `myapp/values.yaml` — the image block

```yaml
image:
  repository: ""
  tag: ""
  pullPolicy: IfNotPresent
```

### `myapp/values.schema.json`

```json
{
  "$schema": "https://json-schema.org/draft-07/schema#",
  "type": "object",
  "additionalProperties": false,
  "required": ["image"],
  "properties": {
    "image": {
      "type": "object",
      "additionalProperties": false,
      "required": ["repository", "tag"],
      "properties": {
        "repository": {"type": "string", "minLength": 1},
        "tag": {"type": "string", "minLength": 1},
        "pullPolicy": {"enum": ["Always", "IfNotPresent", "Never"]}
      }
    }
  }
}
```

### `myapp/templates/_helpers.tpl` — the image reference

```
{{- define "myapp.image" -}}
{{- $tag := required "image.tag is required: the deploy passes the release's version" .Values.image.tag -}}
{{- printf "%s:%s" (required "image.repository is required" .Values.image.repository) $tag -}}
{{- end -}}
```

### `myapp/ci/lint-values.yaml`

```yaml
image:
  repository: registry.invalid/myapp
  tag: v0.0.0-ci
```

### `myapp/.helmignore` — the line it adds

```
ci/
```

There is no `appVersion`: the version the package deploys is the deploy's input, so one chart version
serves every release until the chart itself changes (rule 1). The schema lists every key the chart reads
and refuses any other, so a key misspelled or nested at the wrong level is an error rather than ignored
(rule 5); each new value the chart takes is added to it in the same change. `ci/lint-values.yaml` holds
values that are obviously fake, so lint and render can run; `.helmignore` keeps it out of the published
package (rule 4).

The package's pipeline runs `helm lint --strict --values myapp/ci/lint-values.yaml myapp` on every change,
and a render without the version, which must be refused for that reason — by the schema or by the
helper, whichever runs first. Its failure is tested, never negated with `!`, which errexit ignores:

```sh
if out="$(helm template myapp myapp --set image.repository=x 2>&1)"; then echo "ERROR: rendered without image.tag"; exit 1; fi
printf '%s' "$out" | grep -qE 'image\.tag|/image/tag' || { echo "ERROR: refused for another reason: $out"; exit 1; }
```

Where the package is published, every pipeline, the mainline's included, compares `myapp/` with the
commit it is measured from — the default branch on a branch, the previous mainline commit on the
mainline — and fails if `myapp/` changed while `version:` in `Chart.yaml` did not rise (rule 2). The
publish job runs on the mainline after that check, one at a time, and asks the registry for the version:
present means skip, absent means publish, and any other answer fails the job.

## Other bindings

- **Kustomize.** No package version and no template: the base is the package, each environment an
  overlay, and the image tag is set per deploy with `kustomize edit set image`. Nothing refuses a build
  without the tag, so rule 1's refusal becomes a check in the deploy that the built image reference
  carries one. Rules 3–7 hold; rule 2 applies where the base is published as a versioned artifact.
- **ChartMuseum instead of an OCI registry.** The publish job asks `GET /api/charts/<name>/<version>`
  for 200 or 404.
- **A chart that wraps an upstream one as a dependency.** The upstream's values sit under the dependency's
  name; a values file written flat for the upstream applies none of them, with no warning.

## Rules

1. **The package's version records changes to the package. The version of the software it deploys is a
   required input with no default.** A deploy that leaves it out is refused at render. It never falls back
   to a version the package guesses, such as one derived from the package's own metadata. The pipeline
   proves the refusal with a render that must fail, since the lint fixture sets the version and cannot
   see the fallback come back.
2. **A change to the package's sources without a version change is refused on every path to the
   mainline.** A check that runs only on merge requests is bypassed by every direct push: the publish
   job then sees the version already published and skips it silently. The version rises by what the
   change asks of the values a deploy already passes. A values file that rendered before and no longer
   renders, or is no longer read, is a break.
3. **A package has one source.** When ownership moves, the old copy is deleted in the same change. A
   copy left behind keeps being edited by whoever still reads it, while deploys install the other.
4. **The package's defaults describe no environment, and a required value has no default.** Hosts,
   certificates, node placement, replicas and the addresses of other services belong to each
   environment's values (`ops-deploy`). A linter that needs a required value gets it from a fixture kept
   beside the package and left out of what ships, never from a default. A placeholder default is a
   value every deploy that forgets the setting silently runs with.
5. **Values are checked against a schema that refuses keys it does not know.** A templating tool ignores
   a key nothing reads, so a misspelt key, a dotted key written literally in YAML (`a.b:` is not
   `a: {b:}`), a list written as one string, or a block at the wrong level all render without a word.
   What the package will apply is checked on its rendered output.
6. **Every process the package starts — the main container, an init container, a sidecar, a hook job —
   meets the same security level and the same placement.** A numeric non-root user, no privilege
   escalation, no capabilities, the default syscall filter, and the node constraints the service runs
   under. A helper container that misses them is refused by the platform, or lands where the service
   must not.
7. **The package names the secrets it reads and never holds one.** A secret arrives by reference to an
   existing secret object, by name and key. A component gets only the part of a key pair it needs, such
   as a CA certificate without its key.

## Hard stops

- Asked for the deploy job, the per-environment values or the secrets the deploy writes → stop, use
  `ops-deploy`.
- Asked to write the image the package runs → stop, use the ecosystem's image skill.
- Asked to vendor or fork a third-party chart to change its values → stop; it is consumed at a pinned
  version with the project's own values (`ops-deploy`), and only a change it cannot express earns a
  wrapper.
