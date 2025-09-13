const fs = require("fs");

function main() {
  // 1) Read entire input as a string
  const input = fs.readFileSync(0, "utf-8");
  
  // 2) Split into tokens and prepare to parse
  const tokens = input.trim().split(/\s+/);
  let idx = 0;
  
  // 3) Example: read one integer
  const n = parseInt(tokens[idx++], 10);
  
  // 4) If you have an array of n numbers:
  const arr = [];
  for (let i = 0; i < n; i++) {
    arr.push(parseInt(tokens[idx++], 10));
  }
  
  // 5) Do your processing…
  //    (for demo, let’s just sum them)
  let sum = arr.reduce((a, b) => a + b, 0);
  
  // 6) Print result to stdout
  console.log(sum);
}

// Invoke main
main();
