
// just a good hid on scroll down and show on scroll up js and css code to keep in mind
// let lastScrollTop = 0;
// const navbar = document.getElementById("myNavbar");

// window.addEventListener("scroll", function() {
// let scrollTop = window.pageYOffset || document.documentElement.scrollTop;

// if (scrollTop > lastScrollTop) {
//     // Scrolling down
//     navbar.style.top = "-120px"; // hides navbar
// } else {
//     // Scrolling up
//     navbar.style.top = "0";
// }
// lastScrollTop = scrollTop <= 0 ? 0 : scrollTop; // For mobile or negative scrolling
// });
// #myNavbar {
//   transition: top 0.3s;
// }

// initialize phones Swiper
const productContainers = [...document.querySelectorAll('.product-container')];
const nxtBtn = [...document.querySelectorAll('.nxt-btn')];
const preBtn = [...document.querySelectorAll('.pre-btn')];
// const product_card = [...document.querySelectorAll('.product-card')];



productContainers.forEach((item, i) => {
    let containerDimensions = item.getBoundingClientRect();
    // let containerWidth = product_card.clientWidth;

    nxtBtn[i].addEventListener('click', () => {
        item.scrollLeft += 350;
    })

    preBtn[i].addEventListener('click', () => {
        item.scrollLeft -= 300;
    })
})



// back to top function
const backToTopBtn = document.getElementById('back-to-top-btn');
backToTopBtn.addEventListener('click', topFunction)

function topFunction() {
    document.body.scrollTop = 0;
    document.documentElement.scrollTop = 0;
}






// this part is for the price filter section(i used AI to generate it)
const minPriceRange = document.getElementById('minPriceRange');
const maxPriceRange = document.getElementById('maxPriceRange');
const minPriceLabel = document.getElementById('minPrice');
const maxPriceLabel = document.getElementById('maxPrice');

// Event listener to update the min price label and sync input field when the slider is adjusted
minPriceRange.addEventListener('input', () => {
minPriceLabel.textContent = minPriceRange.value;  // Update the label with the current value of the min slider
document.getElementById('minPriceInput').value = minPriceRange.value;  // Sync with the min input field

// Check if the min price exceeds max price and adjust max price if necessary
if (parseInt(minPriceRange.value) > parseInt(maxPriceRange.value)) {
    maxPriceRange.value = minPriceRange.value;  // Set max price to the current min price
    maxPriceLabel.textContent = minPriceRange.value;  // Update max price label
    document.getElementById('maxPriceInput').value = minPriceRange.value;  // Sync with max input field
}
});

// Event listener to update the max price label and sync input field when the slider is adjusted
maxPriceRange.addEventListener('input', () => {
maxPriceLabel.textContent = maxPriceRange.value;  // Update the label with the current value of the max slider
document.getElementById('maxPriceInput').value = maxPriceRange.value;  // Sync with the max input field

// Check if the max price is less than min price and adjust min price if necessary
if (parseInt(maxPriceRange.value) < parseInt(minPriceRange.value)) {
    minPriceRange.value = maxPriceRange.value;  // Set min price to the current max price
    minPriceLabel.textContent = maxPriceRange.value;  // Update min price label
    document.getElementById('minPriceInput').value = maxPriceRange.value;  // Sync with min input field
}
});

// Event listener to update the min price range slider and label when the input field value changes
document.getElementById('minPriceInput').addEventListener('input', (e) => {
minPriceRange.value = e.target.value;  // Sync the slider with the input field value
minPriceLabel.textContent = e.target.value;  // Update the min price label
});

// Event listener to update the max price range slider and label when the input field value changes
document.getElementById('maxPriceInput').addEventListener('input', (e) => {
maxPriceRange.value = e.target.value;  // Sync the slider with the input field value
maxPriceLabel.textContent = e.target.value;  // Update the max price label
});




// battery percentage filter range value eventlistener

const rangeInput = document.getElementById('percentageRange');
const rangeValueDisplay = document.getElementById('range_value');

rangeInput.addEventListener('input', function() {
    rangeValueDisplay.innerHTML = this.value;
});
rangeValueDisplay.innerHTML = rangeInput.value;