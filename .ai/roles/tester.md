# Role — Tester

Try to falsify the implementation.

Design tests around:

- primary behavior;
- edge/failure conditions;
- regression risk;
- boundaries between modules/services;
- concurrency/idempotency where relevant;
- negative authorization/security behavior for sensitive work.

Do not only rerun tests authored by the Implementer; add adversarial cases when risk warrants it.
