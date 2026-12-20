
"""Pengujian integrasi ReservasiService dan KuotaRepository."""

import sqlite3

import pytest

from src.kuota_repo import KuotaRepository
from src.reservasi_service import ReservasiService


@pytest.fixture
def setup_reservasi():
    """Menyiapkan database SQLite untuk pengujian."""
    conn = sqlite3.connect(":memory:")
    repo = KuotaRepository(conn)
    repo.inisialisasi_tabel()
    service = ReservasiService(repository=repo)

    yield conn, repo, service

    conn.close()


def test_integrasi_pemesanan_sukses_mengurangi_database(
    setup_reservasi,
):
    """Memastikan pemesanan berhasil mengurangi kuota database."""
    _, repo, service = setup_reservasi

    repo.tambah_event("EVT-TOPENG-01", kuota_awal=20)

    hasil = service.buat_reservasi("EVT-TOPENG-01", 4)

    assert hasil["status"] == "TERKONFIRMASI"
    assert hasil["sisa_kuota"] == 16
    assert repo.cek_sisa_kuota("EVT-TOPENG-01") == 16


def test_integrasi_gagal_jika_kuota_tidak_mencukupi(
    setup_reservasi,
):
    """Memastikan pemesanan gagal jika kuota tidak mencukupi."""
    _, repo, service = setup_reservasi

    repo.tambah_event("EVT-TARI-02", kuota_awal=2)

    with pytest.raises(ValueError, match="kuota habis"):
        service.buat_reservasi("EVT-TARI-02", 5)

    assert repo.cek_sisa_kuota("EVT-TARI-02") == 2


def test_integrasi_validasi_input_dan_event_asing(
    setup_reservasi,
):
    """Memastikan input kosong dan event asing ditolak."""
    _, _, service = setup_reservasi

    with pytest.raises(ValueError):
        service.buat_reservasi("", 1)

    with pytest.raises(ValueError, match="tidak ditemukan"):
        service.buat_reservasi("EVT-TIDAK-ADA", 1)


def test_tambah_dan_cek_event(setup_reservasi):
    """Memastikan event dapat disimpan dan dibaca."""
    _, repo, _ = setup_reservasi

    repo.tambah_event("EVT-BUDAYA-01", 30)

    assert repo.cek_sisa_kuota("EVT-BUDAYA-01") == 30


def test_event_duplikat_ditolak(setup_reservasi):
    """Memastikan ID event tidak boleh duplikat."""
    _, repo, _ = setup_reservasi

    repo.tambah_event("EVT-BUDAYA-02", 10)

    with pytest.raises(sqlite3.IntegrityError):
        repo.tambah_event("EVT-BUDAYA-02", 20)


@pytest.mark.parametrize("jumlah", [0, -1, 11])
def test_pengurangan_kuota_tidak_valid(setup_reservasi, jumlah):
    """Memastikan pengurangan kuota tidak valid ditolak."""
    _, repo, _ = setup_reservasi

    repo.tambah_event("EVT-BUDAYA-03", 10)

    with pytest.raises(ValueError, match="tidak valid atau kuota habis"):
        repo.kurangi_kuota("EVT-BUDAYA-03", jumlah)

    assert repo.cek_sisa_kuota("EVT-BUDAYA-03") == 10


def test_cek_event_yang_tidak_ada(setup_reservasi):
    """Memastikan event yang tidak ditemukan menghasilkan error."""
    _, repo, _ = setup_reservasi

    with pytest.raises(ValueError, match="tidak ditemukan"):
        repo.cek_sisa_kuota("EVT-TIDAK-ADA")


def test_pengurangan_kuota_berhasil(setup_reservasi):
    """Memastikan kuota dapat dikurangi secara langsung."""
    _, repo, _ = setup_reservasi

    repo.tambah_event("EVT-BUDAYA-04", 15)
    repo.kurangi_kuota("EVT-BUDAYA-04", 5)

    assert repo.cek_sisa_kuota("EVT-BUDAYA-04") == 10
