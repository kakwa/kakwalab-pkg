# Name of the package
NAME = ldfl

# Version
VERSION = 0.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/kakwa/ldfl

# short summary of what the package provides
SUMMARY = LD_PRELOAD library to intercept and modify libc filesystem operations

# Long version of the summary
DESCRIPTION = LDFL (LD File Liar) is an LD_PRELOAD library that intercepts and modifies libc filesystem operations. It allows logging filesystem interactions, remapping file paths, controlling file access, changing ownership and permissions, and serving memory-based or static content through JSON configuration rules.

# License of the upstream project
LICENSE = MIT

###############################################################################
# Source: upstream release tarball
###############################################################################

URL_SRC = $(URL)/archive/refs/tags/$(VERSION).tar.gz

# Including common rules and targets
include buildenv/Makefile.common

$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	$(WGS) -u $(URL_SRC) -o $(SOURCE_ARCHIVE)
