const moreUsersButton = document.querySelector(".load-more-users");
const loadUserCount = parseInt(moreUsersButton.dataset.loadCount);
const emptyUserState = document.getElementById("empty-user-state");
const userSearchInput = document.getElementById("user-search-input");
const regionSelect = document.querySelector('select[name="region"]');
let offsetUser = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreUsers() {
    const params = new URLSearchParams({
        offset: offsetUser,
        load: loadUserCount + 1,
        search: userSearchInput?.value || "",
        region: regionSelect?.value || ""
    });
    fetch(`/account/admin/users/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("user-grid");
            const usersToRender = data.users.slice(0, loadUserCount);


            if (offsetUser === 0) {
                grid.innerHTML = "";
            }
            if (data.users.length === 0 && offsetUser === 0) {
                emptyUserState.style.display = "block";
                moreUsersButton.style.display = "none";
                return;
            } else {
                emptyUserState.style.display = "none";
            }


            usersToRender.forEach(user => {
                const div = document.createElement("div");
                div.className = "user-card";

                div.innerHTML = `
                    <div class="user-info">
                        <img src="${user.image}" width="50">

                        <div>
                            <strong>${user.name} ${user.surname}</strong><br>
                            ${ user.email }<br>
                            ${ user.phone }<br>
                            ${ user.city }, ${user.region }
                        </div>
                    </div>

                    <span class="user-status ${user.is_online ? 'online' : 'offline'}">
                        ● ${user.is_online ? 'Онлайн' : 'Оффлайн'}
                    </span>

                    <div class="user-right">
                        <a href="/account/admin/cars/?user_id=${user.id}">
                            Подивитися авто
                        </a>
                        <a href="/account/admin/users/${user.id}/edit/">
                            Редагувати
                        </a>
                    </div>
                `;

                grid.appendChild(div);
            });

            offsetUser += data.users.length;

            if (data.users.length <= loadUserCount ||
                (data.users.length === 0 && offsetUser === 0)) {
                moreUsersButton.style.display = "none";
            }
            else{
                 moreUsersButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreUsers();
});

regionSelect.addEventListener("change", () => {
    offsetUser = 0;
    loadMoreUsers();
});

let searchTimeout;
userSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetUser = 0;
        loadMoreUsers();
    }, 300);
});