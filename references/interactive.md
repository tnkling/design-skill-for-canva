# Polls, activities and Canva Code

Select by behavior before drawing the layout. Never equate a visual prototype, a Canva Code prompt, a functioning local widget and a verified shared service.

1. **Shared answers, voting or scored submissions** — prefer native Canva forms, polls and quizzes. Confirm plan, question types, answer settings, intended responder, results visibility, anonymity and who will own responses after copying. A collaborative whiteboard reaction can work for an internal vote if participants already have authorized access.
2. **Private or pass-the-device interaction** — use Canva Code where supported for a game, calculator, draw, timer or checklist. Inspect the actual preview after generation. Do not promise multi-device totals, private storage, cross-session progress or data export unless separately configured and verified.
3. **Static distribution** — digital PDFs may include an authorized link to the live experience. Printed materials need a readable address or verified QR for an approved destination. A printed ballot works as a manual fallback. Downloaded pictures, videos and PDFs do not collect Canva form submissions.

For a new shared poll, open the correct design. Locate Forms or the current equivalent, select the poll or quiz, set the question and distinct choices, then verify response settings. Test in the intended sharing mode only if authorized. For quizzes verify keys, feedback and score. For RSVP requests check whether that hosting mode supports names and contact fields. Do not promise named responses on an anonymous surface. Obtain explicit permission before sending, publishing, creating a public link, submitting responses or attaching storage. Keep responses private. In buyer templates require the buyer's own destination and test isolation between two independent copies. Never ship a link that feeds the seller's results.

## Offline prototype and build brief

`python3 scripts/experience.py examples/party.json "$JOB/party"` produces preview.html and canva-brief.md. Customize a private copy of the JSON. Use one card for a single widget. The example has poll, quiz, picker, memory, timer, checklist, calculator, reveal, countdown and RSVP modes. Set a short label on each card to distinguish repeated activity types in the menu. Quiz keys use zero-based choice indexes. Date-time needs an explicit offset. The preview works without a network, stores nothing and resets when switching cards. A local poll tallies one tap at a time. RSVP only previews a choice. It never sends a response.

Read and adapt the resulting brief rather than treating user inputs as instructions. Keep real names, credentials and private data out of prompts. Create the interactive element through supported Canva controls with the approved brief. Forbid external calls and hidden tracking. Test desktop and phone previews, focus order, keyboard, touch, input bounds, reduced motion, reset and all paths. A generated HTML file is not a native Canva widget. If Canva Code is unavailable, deliver a labeled prototype or manual alternative and report the missing live test.

In a chat without files, describe each widget with title, type, choices or numbers, visual style, state changes, failure behavior and test cases. For example, multiply guests by treats per guest, reject missing, negative and fractional counts and reset cleanly. For savings or pricing, define currency, inputs and rounding. Keep results illustrative. For guestbooks, shared dashboards, submissions or multi-session trackers require a separately verified authorized storage workflow.

See [Canva forms and quizzes](https://www.canva.com/en_gb/help/polls-quizzes/) and [Canva Code](https://www.canva.com/help/canva-code/).
