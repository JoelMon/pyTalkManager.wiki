# Installation

pyTalkManager is still in its early stages of development. It is not
recommended for you to download and try to run pyTalkManager unless you know
what you are doing.

pyTalkManager will be compiled for Windows and packaged for Linux and Mac OS X
for easy installation once pyTalkManager v.1.0 has been released.

If you are still curious and want to install pyTalkManager as it is being
developed then you can follow the instructions in this section to do so.


## Dependencies

There is only one dependency that is not included in the Python's Standard
Library which must be installed.

* [pySide](http://qt-project.org/wiki/PySide) - pySide is used as the
  user interface framework and must be installed on your system for
pyTalkmanager to run. pySide can be downloaded from [here]
(http://qt-project.org/wiki/Category:LanguageBindings::PySide::Downloads).


### Windows

At the moment it requires a bit of effort to run pyTalkManager in its current
state on Windows.

Download the source files for pyTalkManager from the [pyTalkManager
website](https://theodevelopers.github.io/pyTalkManager/) and decompress the
file.

In order to install pyTalkManager you will have to have
[Python3](https://www.python.org/downloads/) installed on your system. Once
Python is installed, you must adjust your system variables so that that you may
run the `python` interpreter without having to `cd` into the Python installed
directory. Instructions for setting system variables can be found in the
[Python documentation](https://docs.python.org/3.4/using/windows.html).

Once Python3 is installed, you must install the [PySide
framework](http://qt-project.org/wiki/PySide_Binaries_Windows).

Once everything is installed correctly, open your terminal and `cd` insto the
directory containing the source files you downloaded from this repository. Run
the command `python main.py` and pyTalkManager will run.


### Linux/GNU

Download the source files for pyTalkManager from the [pyTalkManager
website](https://theodevelopers.github.io/pyTalkManager/) and decompress the
file. main.py is the main script for pyTalkManager.

Make sure you have Python3 and PySide installed.

#### Debian

`sudo apt-get install python3 && sudo apt-get install python3-pyside` Once that
is installed, run `python3 main.py` and pyTalkManager will run. 
