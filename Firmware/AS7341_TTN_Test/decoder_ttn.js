// TTN -> End device -> Payload formatters -> Uplink -> Custom JavaScript.
function decodeUplink(input) {
  if (input.fPort !== 2 || input.bytes.length !== 2) {
    return { errors: ["Attendu : FPort 2 et exactement 2 octets AS7341 Clear."] };
  }
  return {
    data: {
      lumiere_brute: (input.bytes[0] << 8) | input.bytes[1]
    },
    warnings: [],
    errors: []
  };
}
