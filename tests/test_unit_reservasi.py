
"""Pengujian unit untuk layanan reservasi."""

import pytest
from unittest.mock import Mock

from src.reservasi_service import ReservasiService


@pytest.fixture
def repository_mock():
    """Membuat repository tiruan untuk pengujian unit."""
    repo = Mock()
    repo.cek_sisa_kuota.return_value = 15
    return repo


@pytest.fixture
def service(repository_mock):
    """Membuat objek layanan reservasi."""
    return ReservasiService(repository=repository_mock)


def test_reservasi_berhasil(service, repository_mock):
    """Memastikan reservasi berhasil diproses."""
    hasil = service.buat_reservasi("EVT-TOPENG-01", 5)

    assert hasil["status"] == "TERKONFIRMASI"
    assert hasil["id_event"] == "EVT-TOPENG-01"
    assert hasil["jumlah_dipesan"] == 5
    assert hasil["sisa_kuota"] == 15

    repository_mock.kurangi_kuota.assert_called_once_with(
        "EVT-TOPENG-01", 5
    )


def test_id_event_kosong(service):
    """Memastikan ID event kosong ditolak."""
    with pytest.raises(ValueError, match="ID event wajib diisi"):
        service.buat_reservasi("", 1)


def test_id_event_hanya_spasi(service):
    """Memastikan ID event berupa spasi ditolak."""
    with pytest.raises(ValueError, match="ID event wajib diisi"):
        service.buat_reservasi("   ", 1)


@pytest.mark.parametrize("id_event", [None, 123, True])
def test_id_event_bukan_string(service, id_event):
    """Memastikan ID event harus berupa string."""
    with pytest.raises(ValueError, match="ID event wajib diisi"):
        service.buat_reservasi(id_event, 1)


@pytest.mark.parametrize("jumlah", [0, -1, -5])
def test_jumlah_tiket_tidak_valid(service, jumlah):
    """Memastikan jumlah tiket minimal satu."""
    with pytest.raises(ValueError, match="Jumlah tiket minimal 1"):
        service.buat_reservasi("EVT-TOPENG-01", jumlah)


@pytest.mark.parametrize("jumlah", [True, 1.5, "2", None])
def test_jumlah_tiket_bukan_integer(service, jumlah):
    """Memastikan jumlah tiket harus berupa integer."""
    with pytest.raises(ValueError, match="Jumlah tiket minimal 1"):
        service.buat_reservasi("EVT-TOPENG-01", jumlah)


def test_id_event_dihapus_spasinya(service, repository_mock):
    """Memastikan spasi ID event dibersihkan."""
    hasil = service.buat_reservasi(" EVT-TARI-02 ", 2)

    assert hasil["id_event"] == "EVT-TARI-02"
    repository_mock.kurangi_kuota.assert_called_once_with(
        "EVT-TARI-02", 2
    )
