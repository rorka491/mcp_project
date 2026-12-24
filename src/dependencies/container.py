import importlib
import inspect
import pkgutil
from dishka import Provider, make_async_container
from dishka_fastmcp import FastMCPProvider
from src.dependencies.sqlalchemy import SQLAlchemyProvider


def discover_providers(package_name: str) -> list[Provider]:
    package = importlib.import_module(package_name)
    providers: list[Provider] = []

    for module_info in pkgutil.walk_packages(
        package.__path__, prefix=package.__name__ + "."
    ):
        module = importlib.import_module(module_info.name)
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if (
                issubclass(cls, Provider)
                and cls is not Provider
                and cls.__module__ == module.__name__
            ):
                providers.append(cls())

    return providers

# container = make_async_container(
#     FastMCPProvider(),
#     SQLAlchemyProvider(),

# )

container = make_async_container(
    *discover_providers("src.dependencies"),
    FastMCPProvider()
)