// This program writes the Standup Status entry line to output/entry.txt and to the grader output path.
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const line = "Yesterday I shipped three fixes and one new bug; today I'm debugging the bug; blocked by a human who keeps saying 'quick question.'";
const repoOutput = path.join(__dirname, 'output', 'entry.txt');
const graderDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const graderOutput = path.join(graderDir, 'entry.txt');
const bytes = Buffer.from(line, 'utf8');

function writeOrVerify(filePath) {
  try {
    fs.mkdirSync(path.dirname(filePath), { recursive: true });
    fs.writeFileSync(filePath, bytes);
  } catch (writeError) {
    try {
      if (fs.readFileSync(filePath).equals(bytes)) return;
    } catch (readError) {
      throw new Error(`Failed to write or verify ${filePath}: ${readError.message}`, { cause: writeError });
    }
    throw new Error(`Failed to write or verify ${filePath}: existing file does not match the required line`, { cause: writeError });
  }
}

writeOrVerify(repoOutput);
writeOrVerify(graderOutput);
console.log(Array.from(line).length);
