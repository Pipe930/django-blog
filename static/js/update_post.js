document.addEventListener("DOMContentLoaded", () => {
  const tagDataElement = document.getElementById("list-tags-data");
  const tagsData = tagDataElement.getAttribute("data-tags");
  const tagSelectedElement = document.getElementById("list-tags-selected-data");
  const tagsSelectedData =
    tagSelectedElement.getAttribute("data-tags-selected");
  const selectedTagsContainer = document.getElementById("selected-tags");
  const tagsListContainer = document.getElementById("tags-list");
  const tagSearch = document.getElementById("tag-search");
  const hiddenInput = document.getElementById("tags-selected-input");

  const allTags = JSON.parse(tagsData);
  const initialSelected = JSON.parse(tagsSelectedData);
  const selectedTags = new Set(initialSelected);

  console.log(initialSelected);
  console.log(selectedTags);
  console.log(allTags);

  function renderTagsList(filter = "") {
    tagsListContainer.innerHTML = "";

    const filtered = allTags.filter(
      (tag) =>
        tag.toLowerCase().includes(filter.toLowerCase()) &&
        !selectedTags.has(tag)
    );

    filtered.forEach((tag) => {
      const item = document.createElement("button");
      item.classList.add("list-group-item", "list-group-item-action");
      item.textContent = tag;

      item.onclick = () => {
        selectedTags.add(tag);
        renderSelectedTags();
        renderTagsList(tagSearch.value);
      };

      tagsListContainer.appendChild(item);
    });
  }

  function renderSelectedTags() {
    selectedTagsContainer.innerHTML = "";

    selectedTags.forEach((tag) => {
      const html = document.createElement("div");
      html.classList.add("selected-tag");
      html.innerHTML = `
                ${tag}
                <span class="remove-tag">
                    <i class="fa-solid fa-xmark"></i>
                </span>
            `;

      html.querySelector(".remove-tag").onclick = () => {
        selectedTags.delete(tag);
        renderSelectedTags();
        renderTagsList(tagSearch.value);
      };

      selectedTagsContainer.appendChild(html);
    });

    hiddenInput.value = JSON.stringify([...selectedTags]);
  }

  tagSearch.addEventListener("input", () => {
    renderTagsList(tagSearch.value);
  });

  // 👉 Inicializar correctamente en UPDATE
  renderSelectedTags();
  renderTagsList();
});
