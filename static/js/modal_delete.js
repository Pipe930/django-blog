document.addEventListener("DOMContentLoaded", () => {
  const confirmModal = document.getElementById("confirmDeleteModal");
  const deleteForm = document.getElementById("form-confirm-delete");
  const actionForm = deleteForm.getAttribute("action");

  confirmModal.addEventListener("show.bs.modal", (event) => {
    const button = event.relatedTarget;
    url = actionForm + button.getAttribute("data-user-id");
    deleteForm.setAttribute("action", url);
  });

  confirmModal.addEventListener("hidden.bs.modal", () => {
    deleteForm.setAttribute("action", actionForm);
  });
});
