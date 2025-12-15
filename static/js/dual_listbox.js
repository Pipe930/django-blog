const available = document.getElementById("availableList");
const userList = document.getElementById("userList");

const btnAdd = document.getElementById("btnAdd");
const btnRemove = document.getElementById("btnRemove");
const btnAddAll = document.getElementById("btnAddAll");
const btnRemoveAll = document.getElementById("btnRemoveAll");

const hidden = document.getElementById("roleIds");

function toggleSelect(event) {
  event.target.classList.toggle("selected");
  updateButtons();
}

function attachClickEvents(container) {
  container.querySelectorAll("li").forEach((li) => {
    li.addEventListener("click", toggleSelect);
  });
}

attachClickEvents(available);
attachClickEvents(userList);

function updateButtons() {
  btnAdd.classList.toggle(
    "disabled",
    available.querySelectorAll(".selected").length === 0
  );

  btnRemove.classList.toggle(
    "disabled",
    userList.querySelectorAll(".selected").length === 0
  );
}

function move(from, to) {
  const selected = Array.from(from.querySelectorAll(".selected"));

  selected.forEach((li) => {
    li.classList.remove("selected");
    to.appendChild(li);
  });

  updateHiddenInput();
  updateButtons();
}

function moveAll(from, to) {
  const items = Array.from(from.querySelectorAll("li"));

  items.forEach((li) => {
    li.classList.remove("selected");
    to.appendChild(li);
  });

  updateHiddenInput();
  updateButtons();
}

function updateHiddenInput() {
  const ids = [...userList.querySelectorAll("li")].map((li) => li.dataset.id);
  hidden.value = JSON.stringify(ids);
}

btnAdd.addEventListener("click", () => move(available, userList));
btnRemove.addEventListener("click", () => move(userList, available));

btnAddAll.addEventListener("click", () => moveAll(available, userList));
btnRemoveAll.addEventListener("click", () => moveAll(userList, available));

updateHiddenInput();
updateButtons();
