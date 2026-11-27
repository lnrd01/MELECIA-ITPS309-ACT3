// 1) Camera buttons on the profile page: submit as soon as a file is chosen
document.querySelectorAll("form.auto-submit input[type=file]").forEach((input) => {
    input.addEventListener("change", () => {
        if (input.files.length) input.closest("form").submit();
    });
});

// 2) Edit page: live preview of the chosen image before saving
document.querySelectorAll("input[type=file][data-preview]").forEach((input) => {
    input.addEventListener("change", () => {
        const file = input.files[0];
        if (!file) return;
        const url = URL.createObjectURL(file);
        const target = input.dataset.preview;

        if (target === "avatar-preview") {
            const img = document.getElementById("avatar-preview");
            const placeholder = document.getElementById("avatar-placeholder");
            img.src = url;
            img.hidden = false;
            if (placeholder) placeholder.hidden = true;
        } else if (target === "cover-preview") {
            document.getElementById("cover-box").style.backgroundImage = `url('${url}')`;
        }
    });
});

// 3) Auto-hide toast messages
document.querySelectorAll(".toast").forEach((toast) => {
    setTimeout(() => toast.classList.add("toast--hide"), 3500);
});
