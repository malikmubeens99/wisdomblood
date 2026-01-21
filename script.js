function toggleMenu() {
    document.getElementById('navLinks').classList.toggle('active');
}

function toggleFaq(element) {
    const allFaqs = document.querySelectorAll('.faq-item');
    allFaqs.forEach(faq => {
        if (faq !== element) {
            faq.classList.remove('active');
        }
    });
    element.classList.toggle('active');
}

const blogData = {
    1: { title: "Compatibility", text: "Details about blood compatibility..." },
    2: { title: "Donor Tribute", text: "Stories of our donors..." },
    3: { title: "O Negative", text: "Why O- is important..." }
};

function openBlog(id) {
    const modal = document.getElementById('blogModal');
    if(blogData[id]) {
        document.getElementById('modalTitle').innerText = blogData[id].title;
        document.getElementById('modalText').innerText = blogData[id].text;
        modal.classList.add('active');
    }
}

function closeModal(event) {
    if (event.target.classList.contains('modal-overlay') || event.target.closest('.modal-close')) {
        document.getElementById('blogModal').classList.remove('active');
    }
}

function searchDonors() {
    alert("Searching for donors...");
}

function registerDonor(event) {
    event.preventDefault();
    alert("Registration Successful!");
}