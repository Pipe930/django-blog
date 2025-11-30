document.addEventListener("DOMContentLoaded", () => {
  const confirmModal = document.getElementById("confirmDeleteModal");
  const deleteForm = document.getElementById("form-confirm-delete");
  const form = document.getElementById("form-confirm-delete");

  confirmModal.addEventListener("show.bs.modal", (event) => {
    const button = event.relatedTarget;
    const url =
      form.getAttribute("action") + button.getAttribute("data-user-id");
    deleteForm.setAttribute("action", url);
  });
});
