const dateInput = document.querySelector('input[name="date"]');
if (dateInput) {
  const now = new Date();
  const localDate = new Date(now.getTime() - now.getTimezoneOffset() * 60000);
  dateInput.min = localDate.toISOString().slice(0, 10);
}

const form = document.querySelector('.full-form');
if (form) {
  const fields = form.elements;
  const query = new URLSearchParams(location.search);
  for (const name of ['pickup', 'destination', 'date', 'time', 'passengers', 'vehicle']) {
    if (query.has(name)) fields.namedItem(name).value = query.get(name);
  }
  const returnDate = fields.namedItem('returnDate');
  const returnLabel = returnDate.closest('label');
  const vehicle = fields.namedItem('vehicle');
  const passengers = fields.namedItem('passengers');
  const journey = fields.namedItem('journey');
  const pickupDate = fields.namedItem('date');

  function validate() {
    const capacity = Number(vehicle.selectedOptions[0]?.dataset.capacity);
    vehicle.setCustomValidity(capacity && Number(passengers.value) > capacity ?
      `${vehicle.value} carries up to ${capacity} passengers. Choose another vehicle or No preference.` : '');
    const isReturn = journey.value === 'Return';
    returnLabel.hidden = !isReturn;
    returnDate.required = isReturn;
    returnDate.disabled = !isReturn;
    returnDate.min = pickupDate.value || pickupDate.min;
    for (const name of ['fullName', 'pickup', 'destination']) {
      const field = fields.namedItem(name);
      field.setCustomValidity(field.value && !field.value.trim() ? 'Please enter a value.' : '');
    }
  }
  form.addEventListener('input', validate);
  form.addEventListener('change', validate);
  validate();

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    validate();
    if (!form.reportValidity()) return;
    const values = new FormData(form);
    const lines = [
      ['Name', 'fullName'], ['Pickup', 'pickup'], ['Destination', 'destination'],
      ['Pickup date', 'date'], ['Pickup time', 'time'], ['Passengers', 'passengers'],
      ['Preferred vehicle', 'vehicle'], ['Journey', 'journey'], ['Return date', 'returnDate'],
      ['Luggage', 'luggage'], ['Additional details', 'message']
    ].flatMap(([label, key]) => {
      const value = values.get(key)?.trim();
      return value ? [`${label}: ${value}`] : [];
    });
    const url = new URL(form.action);
    url.searchParams.set('text', ['Hello Serenda Travels, I’d like a transport quote.', '', ...lines].join('\n'));
    window.open(url.toString(), '_blank', 'noopener,noreferrer');
  });
}
