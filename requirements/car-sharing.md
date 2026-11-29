# Car sharing: starting requirements

> A training example in the style of a city car-sharing service such as MOL Limo. These are not MOL Limo's real requirements or rules.
> This is the starting document for `/grill-with-docs`. It is short on purpose: the grilling finds the details.
> The screens are sketched in [`car-sharing-mockup.html`](car-sharing-mockup.html). Open it in a browser.

We want a car-sharing service for one city, with a driver app and an operator view.

## Driver

1. Sign up and sign in with an email address and a password.
2. See the available cars on a map and in a list, with model, fuel or battery level, and distance.
3. Reserve a car for a short time, free of charge, and cancel the reservation.
4. Before unlocking, report visible damage with a short note.
5. Unlock the car when standing next to it. This starts the trip.
6. Park on the way without ending the trip. Parked minutes cost less.
7. End the trip only inside the service area.
8. Pay by the minute. Drivers with a monthly plan pay a lower rate.
9. See a receipt at the end of each trip, and a history of past trips.

## Operator

10. See the whole fleet with each car's status (available, reserved, in a trip, in maintenance) and fuel or battery level.
11. Take a car out of service for maintenance, and put it back.
12. See the damage reports, newest first.

**Not now:** ID and licence checks, real payments, real maps and GPS (positions come from seed data), push notifications.

**Technology:** your own stack, recorded with `/onboard` in `docs/agents/stack.md`. Every slice runs its tests with one verify command.

**First live feature:** requirement 2, see the available cars. It is built as the walking skeleton: one thin slice through database, API, UI and tests.
