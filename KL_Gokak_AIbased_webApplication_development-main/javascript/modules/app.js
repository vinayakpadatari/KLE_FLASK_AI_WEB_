import { add, multiply, company } from "./calculator.js";

console.log(add(10, 20));
console.log(multiply(5, 5));
console.log(company);


// Explanation
// - export makes functions and variables available to other files.
// - import brings those functions and variables into another file.
// - { add, multiply, company } imports named exports.
// - This avoids writing the same code repeatedly.
// Real-world application: Separating authentication, API calls, calculations and user-interface logic into different files.