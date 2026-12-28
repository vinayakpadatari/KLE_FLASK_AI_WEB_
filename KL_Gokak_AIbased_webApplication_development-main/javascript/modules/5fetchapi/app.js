async function getUsers() {

    const response = await fetch(
        "https://jsonplaceholder.typicode.com/users"
    );

    const users = await response.json();

    console.log(users);
}

getUsers();


// Explanation
// - fetch() sends a request to the given URL.
// - await waits for the server response.
// - response.json() converts the response body into JavaScript data.
// - console.log(users) displays the returned information.
// Real-world application: Fetching weather information, student records, product details and AI-generated responses.