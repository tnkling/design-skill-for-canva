/* Local only. Run after compiling examples/party.json into a temporary folder. */
const fs = require("node:fs");
const assert = require("node:assert/strict");
const { JSDOM, VirtualConsole } = require("jsdom");
const errors = [];
const consoleLog = new VirtualConsole();
consoleLog.on("jsdomError", (err) => errors.push(err));
const dom = new JSDOM(fs.readFileSync(process.argv[2], "utf8"), {
  runScripts: "dangerously",
  virtualConsole: consoleLog,
});
try {
  const d = dom.window.document;
  const get = (s) => d.querySelector(s),
    buttons = () => [...d.querySelectorAll("#stage button")];
  const choose = (i) => d.querySelectorAll("nav button")[i].click();
  const msg = () => get("#message").textContent;
  assert.equal(d.querySelectorAll("nav button").length, 10);
  buttons()[0].click();
  buttons()[2].click();
  assert.match(msg(), /2$/);
  assert.match(buttons()[0].textContent, /50%/);
  get("#reset").click();
  assert.equal(msg(), "");
  choose(1);
  for (const k of [1, 2, 0]) {
    buttons()[k].click();
    assert.equal(msg(), "Correct!");
    buttons().at(-1).click();
  }
  assert.equal(get("#stage strong").textContent, "3 / 3");
  choose(2);
  const drawn = new Set();
  for (let i = 0; i < 4; i++) {
    buttons()[0].click();
    drawn.add(get("#stage strong").textContent);
  }
  assert.equal(drawn.size, 4);
  assert(buttons()[0].disabled);
  choose(3);
  assert.equal(buttons().length, 12);
  buttons()[0].click();
  buttons()[1].click();
  assert.match(msg(), /1 move/);
  get("#reset").click();
  assert.equal(msg(), "");
  assert.ok(buttons().every((b) => !b.disabled));
  choose(4);
  buttons()[0].click();
  assert.equal(buttons()[0].textContent, "Pause");
  buttons()[0].click();
  assert.equal(buttons()[0].textContent, "Resume");
  choose(5);
  buttons()[2].click();
  assert.equal(msg(), "1 / 4");
  buttons()[2].click();
  assert.equal(msg(), "0 / 4");
  choose(6);
  assert.equal(get("#stage strong").textContent, "36 Cookies");
  get("input").value = "-1";
  get("input").oninput();
  assert.match(get("#stage strong").textContent, /whole/);
  choose(7);
  buttons()[1].click();
  assert(buttons()[1].disabled);
  choose(8);
  assert(!get("#stage strong").textContent.includes("NaN"));
  choose(9);
  buttons()[1].click();
  assert.match(msg(), /preview only/);
  choose(0);
  assert.equal(msg(), "");
  assert.equal(buttons()[0].textContent, "Gingerbread stars · 0");
  assert.deepEqual(errors, []);
  console.log("All 10 activity smoke checks passed.");
} finally {
  dom.window.close();
}
