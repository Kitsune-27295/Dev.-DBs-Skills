# Nonconformance, CAPA and process control

Read before a disposition, a CAPA closure or a reaction to a control chart. Regulatory facts checked 2026-12-28.

## Standards

- **US medical devices:** since 2 February 2026 21 CFR 820 is the Quality Management System Regulation, incorporating
  ISO 13485:2016; old section numbers such as 820.90, 820.100 and 820.198 no longer exist. Map to ISO 13485 clauses
  (nonconforming product 8.3, corrective 8.5.2, preventive 8.5.3) plus the remaining part 820 provisions.
- Automotive IATF 16949, aerospace AS9100: customer approval or notification may be required. Check the revision in
  force and customer-specific requirements.

## Order of work

1. Contain first: identify, segregate, block in the system, trace other lots, WIP, stock and shipments.
2. Record requirement, actual measurements, quantity, lot, evidence.
3. Disposition by the authorized board: use-as-is (engineering justification, customer concession where required),
   rework (to full conformance, re-inspect), repair (permanent deviation), return, scrap. Need for parts is not a
   justification. Safety characteristics are not used as is.
4. Root cause verified by data. "Human error", "retrain" or the problem restated are signs of stopping early. 5 whys
   for one chain; fishbone or fault tree for interacting causes; 8D where the customer asks.
5. CAPA: owner, date, evidence. Verify implementation, then validate effect with a window chosen in advance. A
   recurrence reopens it.

Suspected falsified certificates, or bad product already shipped, escalate at once; reporting duties have deadlines.

## Control charts

Charts by data type: individuals-moving range, X-bar/R or S, p, np, c, u. Western Electric rules: 1 point beyond 3
sigma; 2 of 3 beyond 2 sigma, same side; 4 of 5 beyond 1 sigma, same side; 8 in a row on one side of centre. Trend (6)
and alternation (14) rules are additions; say which set is used, since more rules mean more false alarms. Adjusting a
stable process increases variation.

Control limits come from the process; specification limits from the requirement. Cp ignores centring, Cpk does not;
Pp/Ppk use overall variation. Capability is meaningless without stability and an adequate measurement system.

## Sampling

ANSI/ASQ Z1.4 and ISO 2859-1 (new edition 2026) define AQL plans and switching rules: from normal to tightened after 2
of 5 or fewer consecutive lots are not accepted, back after 5 consecutive accepted; read your edition for reduced and
discontinuation rules. Acceptance sampling does not prove a lot is defect free.
