from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = "-e ."


def get_requirements(filepath: str) -> List[str]:
    requirements = []

    with open(filepath) as file_obj:
        requirements = file_obj.readlines()
        requirements = [i.strip() for i in requirements]

    if HYPHEN_E_DOT in requirements:
        requirements.remove(HYPHEN_E_DOT)

    # return requirements


setup(
    name="ML_Pipeline_Project",
    version="0.0.1",
    description="This is a ML Pipeline Project",
    author="Deepu Kesarwani",
    author_email="deepukesarwani38@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)