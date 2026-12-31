# Amendments

No approved specification deviations or erratum fixes have been recorded.

## Provider-account rule

Tabiri legitimately uses two distinct data providers or sources when a secondary
licensed hockey or archive adapter is used, for example API-Sports plus a
secondary/licensed hockey or archive adapter. These are not one monolithic
feed.

"One account, one key" applies strictly to prohibiting multi-account creation,
fake email rotation, or key-pooling within a single provider. It does not
forbid separate legitimate credentials or adapters for two distinct providers.

Each provider must keep its own configuration/environment key, rate-limit
budget, audit log, and source tag. A provider-specific key must never be
pooled, rotated, or substituted for another provider's key.


