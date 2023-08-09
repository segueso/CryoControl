# CryoControl
This is a python package to control a MI instruments cryostation, as the one used in the var**t**ma experiment of the Spin Physics Group at ETH Zurich.

The provided API is flexible and enables querying and setting of parameters directly from the cryostation server.
Additionally, it is capable to log the read-back data directly to an influxdb server

## Installation
1. Create a virtual environment for this project, e.g. using `conda`,

```conda create --name cryo_py310 python=3.10```

2. Clone the repository to a local directory named `CryoControl`.
3. Navigate with the Terminal to the directory you just created and run the following command

```pip install -e .```