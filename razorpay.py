import razorpay
client = razorpay.Client(auth=("rzp_test_kwmsIMT5vl2YlL", "bptuOscMEy09rNn5BMpSRUF7"))

client.order.create({
  'amount':50000,
  'currency': 'INR',
  'receipt': 'rcptid_11',
  'payment': {
    'capture': 'automatic',
    'capture_options': {
      'automatic_expiry_period': 12,
      'manual_expiry_period': 7200,
      'refund_speed': 'optimum'
    }  
  }
})