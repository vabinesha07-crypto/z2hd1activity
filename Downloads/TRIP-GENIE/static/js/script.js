const startDate = document.getElementById("start_date");
const endDate = document.getElementById("end_date");

if (startDate && endDate) {
  startDate.addEventListener("change", () => {
    endDate.min = startDate.value;
    if (endDate.value && endDate.value < startDate.value) {
      endDate.value = startDate.value;
    }
  });
}
