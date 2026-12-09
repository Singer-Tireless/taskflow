function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== "") {
    const cookies = document.cookie.split(";");
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      // Проверяем, начинается ли строка куки с нужного имени
      if (cookie.substring(0, name.length + 1) === name + "=") {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}

const csrftoken = getCookie("csrftoken");
document.querySelectorAll(".status-select").forEach((select) => {
  select.addEventListener("change", function () {
    const taskId = this.dataset.taskId;
    const newStatus = this.value;
    fetch(`/api/tasks/${taskId}/status/`, {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": getCookie("csrftoken"),
      },
      mode: "same-origin",
      body: JSON.stringify({ status: newStatus }),
    }).then((response) => {
      if (response.ok) {
        const card = document.getElementById(`task-card-${taskId}`);
        const targetCol = document.getElementById(`col-${newStatus}`);
        targetCol.appendChild(card);
      }
    });
  });
});
