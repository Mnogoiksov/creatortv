# CreatorTV

An internet television platform prototype that organizes creator videos, archive content, premieres and scheduled live blocks into continuous channels. Its core engineering problem is resolving what should play at a particular time and handling gaps, scheduling conflicts and media delivery.

## Capabilities

- Channel schedules, time slots, now-playing state and fallback selection.
- Creator studio for media uploads, scheduling and audience analytics.
- PostgreSQL persistence, migrations, background jobs and FFmpeg/HLS processing.
- Creator authentication, moderation and advertising telemetry.
- Live ingest and CDN integration remain future work; no production service is claimed.

## Application screenshots

Captured from an isolated copy of the original Next.js frontend using its built-in offline fallback data, offline fonts, and substituted example creator names. External requests and write operations were blocked. Media is represented by placeholders. No live video, authenticated studio dashboard or running backend was demonstrated.

### Channel discovery
![Channel discovery](screenshots/01-home.png)

### Studio sign-in
![Studio entry](screenshots/02-studio-entry.png)

### Channel guide and programming schedule

![Channel guide](screenshots/03-channel-schedule.png)

The original TV Mode UI rendered a fictional channel and five schedule blocks from an isolated local mock API. No actual streaming or production scheduler execution was performed.

## Architecture

```mermaid
flowchart LR
    A[Next.js viewer and studio] --> B[FastAPI]
    B --> C[(PostgreSQL)]
    B --> D[Channel scheduler]
    B --> E[Background job queue]
    E --> F[FFmpeg / HLS assets]
    D --> A
```

## Selected source

[Schedule window](samples/schedule_window.py) — original scheduler methods for UTC day windows, clipping slots and sorting daily slots. The excerpt depends on the private Slot model and is not standalone.

## Stack

TypeScript · React · Next.js · Python · FastAPI · SQLAlchemy · PostgreSQL · Alembic · FFmpeg · HLS

## Repository scope

Technical showcase only. Full application, private media, production account details, OAuth configuration, databases, deployment settings and stored uploads are excluded.
