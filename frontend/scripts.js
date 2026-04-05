document.addEventListener('DOMContentLoaded', function() {
    const newTaskButton = document.getElementById('newTaskButton');
    const taskList = document.getElementById('taskList');

    // Fetch all tasks
    axios.get('/tasks')
        .then(response => {
            taskList.innerHTML = '';
            response.data.forEach(task => {
                const taskElement = document.createElement('div');
                taskElement.textContent = `${task.title} - ${task.description}`;
                taskList.appendChild(taskElement);
            });
        })
        .catch(error => {
            console.error('Error fetching tasks:', error);
        });

    // Create new task
    newTaskButton.addEventListener('click', () => {
        const title = prompt('Enter task title:');
        const description = prompt('Enter task description:');

        if (title && description) {
            const task = { title: title, description: description };
            axios.post('/tasks', task)
                .then(response => {
                    // Refresh task list
                    window.location.reload();
                })
                .catch(error => {
                    console.error('Error creating task:', error);
                });
        }
    });
});