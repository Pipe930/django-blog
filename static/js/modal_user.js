document.addEventListener("DOMContentLoaded", () => {
  const confirmModal = document.getElementById("confirmDeleteModal");
  const deleteForm = document.getElementById("form-confirm-delete");

  confirmModal.addEventListener("show.bs.modal", (event) => {
    const button = event.relatedTarget;
    const urlDelete = "/users/delete/";

    const url = urlDelete + button.getAttribute("data-user-id");
    deleteForm.setAttribute("action", url);
  });
});
