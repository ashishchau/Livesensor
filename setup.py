from setuptools import find_packages, setup

from typing import List



def get_requirements()->List[str]:
    requirements_list = list[str] = []

    return requirements_list
 

setup(
    name = 'sensor',
    version = '0.1',
    author = 'Ashish',
    author_email = 'ashishchaudhary5252@gmail.com',
    packages = find_packages(),
    install_requires = get_requirements(),

)
