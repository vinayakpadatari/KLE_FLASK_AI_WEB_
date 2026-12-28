async function getStudent() {

    console.log("Fetching student information...");

    const response = await fetch(
        "https://jsonplaceholder.typicode.com/users/1"
    );

    const student = await response.json();

    console.log(student.name);
}

getStudent();

console.log("Application is running...");
``



// Explanation
// - async declares an asynchronous function.
// - await pauses execution inside that function until the awaited operation settles.
// - JavaScript can continue executing other tasks while waiting.
// - The result becomes available after the asynchronous operation completes.
// Important: Async/await does not make an API request instantaneous. // It makes asynchronous code easier to read and manage.


