import os
import sys
import tempfile
import pytest
from PIL import Image

# Adiciona o diretório src ao path de importação
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from enterprise_qr_gen.validators import normalizar_e_validar_url
from enterprise_qr_gen.engine import QRGeneratorEngine


def test_normalizar_e_validar_url_sucesso():
    # URL completa
    url, err = normalizar_e_validar_url("https://saavedra.com.br")
    assert err is None
    assert url == "https://saavedra.com.br"

    # Sem protocolo -> deve adicionar https://
    url, err = normalizar_e_validar_url("saavedra.com.br/formulario")
    assert err is None
    assert url == "https://saavedra.com.br/formulario"

    # Localhost
    url, err = normalizar_e_validar_url("http://localhost:8000")
    assert err is None
    assert url == "http://localhost:8000"


def test_normalizar_e_validar_url_falhas():
    # Vazio
    url, err = normalizar_e_validar_url("")
    assert url is None
    assert "não pode estar vazio" in err

    # Inválido
    url, err = normalizar_e_validar_url("palavra_sem_ponto_nem_dominio")
    assert url is None
    assert "válido" in err


def test_qr_generator_engine_gerar_imagem_simples():
    img = QRGeneratorEngine.gerar_qr_code(
        data="https://saavedra.com.br",
        fill_color="#1a365d",
        back_color="#ffffff",
        box_size=10,
    )
    assert isinstance(img, Image.Image)
    assert img.size[0] > 100
    assert img.size[1] > 100


def test_qr_generator_engine_com_logo():
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name
        logo_img = Image.new("RGBA", (100, 100), color=(255, 0, 0, 255))
        logo_img.save(tmp_path)

    try:
        img = QRGeneratorEngine.gerar_qr_code(
            data="https://saavedra.com.br",
            logo_path=tmp_path,
            fill_color="#1a365d",
            back_color="#ffffff",
            box_size=10,
        )
        assert isinstance(img, Image.Image)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def test_qr_generator_engine_resolucoes():
    img_normal = QRGeneratorEngine.gerar_qr_code("https://exemplo.com", box_size=10)
    img_hd = QRGeneratorEngine.gerar_qr_code("https://exemplo.com", box_size=25)
    assert img_hd.size[0] > img_normal.size[0]


def test_qr_generator_engine_svg():
    svg_str = QRGeneratorEngine.gerar_svg(
        data="https://saavedra.com.br",
        fill_color="#1a365d",
        back_color="#ffffff",
    )
    assert "<svg" in svg_str
    assert "</svg>" in svg_str


def test_qr_generator_engine_salvar_multiplos_formatos():
    img = QRGeneratorEngine.gerar_qr_code("https://saavedra.com.br")
    with tempfile.TemporaryDirectory() as tmpdir:
        # PNG
        p_png = os.path.join(tmpdir, "qr.png")
        QRGeneratorEngine.salvar_arquivo(p_png, img, "https://saavedra.com.br")
        assert os.path.exists(p_png)
        assert os.path.getsize(p_png) > 0

        # JPG
        p_jpg = os.path.join(tmpdir, "qr.jpg")
        QRGeneratorEngine.salvar_arquivo(p_jpg, img, "https://saavedra.com.br")
        assert os.path.exists(p_jpg)
        assert os.path.getsize(p_jpg) > 0

        # PDF
        p_pdf = os.path.join(tmpdir, "qr.pdf")
        QRGeneratorEngine.salvar_arquivo(p_pdf, img, "https://saavedra.com.br")
        assert os.path.exists(p_pdf)
        assert os.path.getsize(p_pdf) > 0

        # SVG
        p_svg = os.path.join(tmpdir, "qr.svg")
        QRGeneratorEngine.salvar_arquivo(p_svg, img, "https://saavedra.com.br")
        assert os.path.exists(p_svg)
        assert os.path.getsize(p_svg) > 0


def test_processar_arquivo_lote_csv():
    with tempfile.NamedTemporaryFile(suffix=".csv", mode="w", delete=False, encoding="utf-8") as tmp:
        tmp.write("URL,Nome\n")
        tmp.write("https://link1.com,qr_um\n")
        tmp.write("https://link2.com,qr_dois\n")
        tmp_path = tmp.name

    try:
        itens = QRGeneratorEngine.processar_arquivo_lote(tmp_path)
        assert len(itens) == 2
        assert itens[0] == ("https://link1.com", "qr_um")
        assert itens[1] == ("https://link2.com", "qr_dois")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def test_qr_generator_engine_clipboard():
    img = QRGeneratorEngine.gerar_qr_code("https://saavedra.com.br")
    if sys.platform == "win32":
        res = QRGeneratorEngine.copiar_para_clipboard(img)
        assert res is True
