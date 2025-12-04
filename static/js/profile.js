document.addEventListener("DOMContentLoaded", function () {
  const tabButtons = document.querySelectorAll('[data-bs-toggle="tab"]');
  const tabPanes = document.querySelectorAll(".tab-pane");

  tabButtons.forEach((btn) => {
    btn.addEventListener("shown.bs.tab", (event) => {
      tabPanes.forEach((pane) => {
        pane.classList.add("d-none");
      });

      const targetSelector = event.target.getAttribute("data-bs-target");
      const targetPane = document.querySelector(targetSelector);
      if (targetPane) targetPane.classList.remove("d-none");
    });
  });

  const activePane = document.querySelector(".tab-pane.show.active");
  tabPanes.forEach((p) => {
    if (p !== activePane) p.classList.add("d-none");
  });
});
