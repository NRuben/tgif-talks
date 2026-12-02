# MFE Bridge demo

Throwaway vanilla JavaScript demo.
Run `bun run start` in this directory (Bun 1.4.5).
The server listens only on `127.0.0.1:4747`; set `PORT` to override it.
There is no install step: Bun bundles `createBridgeContext` from the local
`/Users/Noah.Ruben/dev/dvag/mfe-bridge/src/core.ts` checkout at startup and serves
it from memory as `/bridge.js`.
This is the implementation exported by `@dvag/mfe-bridge` (checkout verified at
`957f4a6cfee0ac8fd0a114aa98c9dfff77515344`).
Each HTML file contains its own inline demo script and imports that module.
`server.js` is the only JavaScript file on disk.

| Scenario | URL |
| --- | --- |
| 1. Nested iframes (Shell ↔ A ↔ B) | [shell-nested.html](http://127.0.0.1:4747/shell-nested.html) |
| 2. Sibling iframes (Shell ↔ A and Shell ↔ B) | [shell-siblings.html](http://127.0.0.1:4747/shell-siblings.html) |
| 3. Inline MFEs (same links, one window) | [shell-inline.html](http://127.0.0.1:4747/shell-inline.html) |

`/` and `/shell.html` also open the nested scenario.
[A](http://127.0.0.1:4747/a.html) and [B](http://127.0.0.1:4747/b.html) also open
standalone; with no host, their send buttons are disabled.
Colors: Shell `#004B49`, A `#6D28A8`, B `#A75F74` (muted dusty rose).

Wait for the connection badges, then click **Select product** in A or **Add item**
in B for an upstream event and a downstream receipt, or **Ping** in Shell for
the reverse round trip.
In scenario 1, use **Add item** or **Ping B via A** to see the explicit relay in A’s log.

**Manual pages:** the same three scenarios exist as separate pages where nothing
happens automatically and every handshake step is an always-visible button:

| Scenario | URL |
| --- | --- |
| Manual 1. Nested | [manual-nested.html](http://127.0.0.1:4747/manual-nested.html) |
| Manual 2. Siblings | [manual-siblings.html](http://127.0.0.1:4747/manual-siblings.html) |
| Manual 3. Inline | [manual-inline.html](http://127.0.0.1:4747/manual-inline.html) |
| Manual 4. Two shells, one MFE (A, B shells; C MFE; no iframes) | [manual-two-shells.html](http://127.0.0.1:4747/manual-two-shells.html) |

| Where | Button | Calls |
| --- | --- | --- |
| Host (Shell, and A for B) | Register A / B | `registerChildMFE(id)` plus its handlers |
| MFE (A, B) | Announce … to host | `announceToHost(id)` (retries every 100 ms until acked) |
| Host | Send ack to … | `sendAck(id)`, enabled once an announce arrived |
| MFE | Reset announce | `resetAnnounce()` |

The manual iframes are `manual-a.html` and `manual-b.html`.
Announcing before registering is fine: the host logs `announce-not-registered` and the MFE keeps retrying every 100 ms until the child is registered and acked.
The log panels show the handshake events (`⇄ announce-received`, `ack-pending`, `ack-sent`, `ack-received`, …).
The handshake is also logged to the browser console with a `[bridge /path]` prefix on all pages.
`server.js` injects this logging and `sendAck` into the bundled `core.ts` at build time; the bridge checkout is untouched.
On manual pages the host withholds the ack until **Send ack** is clicked.
Note that `onConnection` already fires when the host receives the port, before the ack is sent.
The inline scenario defines both MFEs directly in Shell’s document, with a
separate bridge context per MFE and no iframes.
