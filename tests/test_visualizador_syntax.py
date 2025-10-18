import importlib


def test_import_visualizador():
    mod = importlib.import_module('src.visualizador')
    assert hasattr(mod, 'main'), 'El módulo src.visualizador debe exponer la función main'
