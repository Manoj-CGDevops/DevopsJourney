function add(a, b) {
  return a + b;
}

// simple test
if (add(2, 3) !== 5) {
  throw new Error("Test failed!");
}

console.log("✅ Test passed!");