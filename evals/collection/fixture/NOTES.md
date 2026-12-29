# Working notes
- Goal: stop double bookings. Constraint: no schema change before 30 June (finance freeze).
- Tried a process-wide lock: failed, two workers run in production.
- Release 2.4 candidate built from commit 9f3c; tests ran on 9f3a.
- Deploy: `./deploy.sh`; migration 014 adds bookings.status. Older mobile clients read seatsLeft.
- Payout P-118 timed out at 09:12; not yet checked with the provider.
- Export feature shipped 1 June to reduce support tickets (120/week before).
