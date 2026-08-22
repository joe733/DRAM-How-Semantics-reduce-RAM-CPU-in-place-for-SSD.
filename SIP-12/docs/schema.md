# Basic Schema

SIP-12 uses semantically reduced payloads based on central axis-oriented nodes.

## Bundle

```text
bundle
  id
  version
  domain
  authority
  created_at
  axis_nodes[1..3]
  guardrails
  asserted_patent_provenance_date
  rights_holder
  licence_status
```

## Axis node

```text
axis_node
  axis_id
  invariant
  risk
  projections[1..4]
```

## Projection

```text
projection
  type: SPO | LFO | LPO | SFO
  left
  relation
  right
  confidence
```

## Decision guardrails

```text
guardrails
  accept_if
  stage_if
  quarantine_if
  fail_closed_if
```

The schema is intentionally a research draft. It expresses public-safe structure without publishing private semantic ontology or enabling machinery beyond the research surface.
