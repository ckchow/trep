#!/usr/bin/env python3

from setuptools import setup, Extension
import sys
from sysconfig import get_config_var
import os.path
import numpy


def has_header(path):
    INCLUDE = get_config_var('INCLUDEDIR')
    if INCLUDE is None:
        return False
    else:
        return os.path.exists(os.path.join(INCLUDE, *path))


include_dirs = [numpy.get_include()]
cflags = []
ldflags = []
define_macros = []

if sys.platform == 'win32':
    cflags += ['-static-libgcc', '-static-libstdc++']
    ldflags += ['-lpthread']


# Use safe indexing to force bounds and type checks in our numpy array
# accesses.
#define_macros += [("TREP_SAFE_INDEXING", None)]

# If this is a debug build and the valgrind headers are available,
# enable calls to start and stop callgrind instrumentation.
#define_macros += [("USE_CALLGRIND", None)]


################################################################################
# C Extensions
################################################################################

ext_modules = []

_trep = Extension('trep._trep',
                  include_dirs=include_dirs,
                  define_macros=define_macros,
                  extra_compile_args=cflags,
                  extra_link_args=ldflags,
                  sources = [
                      'trep/_trep/midpointvi.c',
                      'trep/_trep/system.c',
                      'trep/_trep/math-code.c',
                      'trep/_trep/frame.c',
                      'trep/_trep/_trep.c',
                      'trep/_trep/config.c',
                      'trep/_trep/potential.c',
                      'trep/_trep/force.c',
                      'trep/_trep/input.c',
                      'trep/_trep/constraint.c',
                      'trep/_trep/frametransform.c',
                      'trep/_trep/spline.c',
                      'trep/_trep/tapemeasure.c',

                      # Constraints
                      'trep/_trep/constraints/distance.c',
                      'trep/_trep/constraints/plane.c',
                      'trep/_trep/constraints/point.c',

                      # Potentials
                      'trep/_trep/potentials/gravity.c',
                      'trep/_trep/potentials/linearspring.c',
                      'trep/_trep/potentials/configspring.c',
                      'trep/_trep/potentials/nonlinear_config_spring.c',

                      # Forces
                      'trep/_trep/forces/damping.c',
                      'trep/_trep/forces/lineardamper.c',
                      'trep/_trep/forces/configforce.c',
                      'trep/_trep/forces/bodywrench.c',
                      'trep/_trep/forces/hybridwrench.c',
                      'trep/_trep/forces/spatialwrench.c',
                      'trep/_trep/forces/pistonexample.c',
                      ],
                  depends=[
                      'trep/_trep/trep.h',
                      'trep/_trep/c_api.h'
                      ])

ext_modules += [_trep]


# Check for OpenGL headers.  If we can't find anything, just don't
# build _polyobject.  There is a python implementation to fallback on.
if sys.platform == 'darwin':
    opengl_link = ['-framework', 'OpenGL']
elif sys.platform == 'win32' and os.path.exists('C:\\Windows\\System32\\opengl32.dll'):
    opengl_link = ['-lopengl32']
elif has_header(['GL', 'gl.h']):
    opengl_link = ['-lGL']
else:
    opengl_link = None

if opengl_link is not None:
    _polyobject = Extension('trep.visual._polyobject',
                            include_dirs=include_dirs,
                            extra_compile_args=[],
                            extra_link_args=opengl_link,
                            sources = ['trep/visual/_polyobject.c'])
    ext_modules += [_polyobject]

# this only builds the C extensions. pyproject.toml defines
# the main project stuff
setup(ext_modules=ext_modules)
