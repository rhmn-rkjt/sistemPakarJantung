export class GalatApi extends Error {
  constructor(status, data) {
    super(pesanUmum(status, data))
    this.status = status
    this.kolom = data && typeof data === 'object' ? data : {}
  }
}

function pesanUmum(status, data) {
  if (data?.detail) return data.detail
  if (data?.non_field_errors) return data.non_field_errors.join(' ')
  if (status === 0 || status >= 500) return 'Server tidak merespons. Pastikan backend dan MySQL sudah menyala.'
  return 'Periksa kembali isian Anda.'
}

function token() {
  return document.cookie.match(/(?:^|; )csrftoken=([^;]+)/)?.[1] ?? ''
}

export async function api(alamat, metode = 'GET', isi) {
  let respons
  try {
    respons = await fetch(`/api/${alamat}`, {
      method: metode,
      credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': token() },
      body: isi === undefined ? undefined : JSON.stringify(isi),
    })
  } catch {
    throw new GalatApi(0)
  }
  if (respons.status === 204) return null
  const data = await respons.json().catch(() => null)
  if (!respons.ok) throw new GalatApi(respons.status, data)
  return data
}
