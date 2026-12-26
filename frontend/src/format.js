export const tanggal = (iso, denganJam = true) =>
  iso
    ? new Date(iso).toLocaleString('id-ID', {
        dateStyle: 'long', ...(denganJam && { timeStyle: 'short' }), timeZone: 'Asia/Jakarta',
      })
    : '-'
