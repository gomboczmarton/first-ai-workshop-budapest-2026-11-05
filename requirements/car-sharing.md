# Car sharing: starting requirements

> A training example in the style of a city car-sharing service such as MOL Limo. These are not MOL Limo's real requirements or rules.
> This is the starting document for `/grill-with-docs`. It is short on purpose: the grilling finds the details.

We want a simple car-sharing app for one city. A driver can:

1. See the available cars on a map, with their fuel or battery level.
2. Reserve a car for a short time, free of charge.
3. Unlock the car when standing next to it.
4. Drive, and park on the way without ending the rental.
5. End the rental only inside the service area.
6. Pay by the minute, and see a receipt at the end.

**Not now:** registration and ID checks, real payments, real maps and GPS.

**Technology:** one self-contained HTML file (see `docs/adr/0001-one-self-contained-html-file.md`).
