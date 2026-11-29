# Name of the package
NAME = strangle-server

# Version
VERSION = 0.0.0

# Revision number
RELEASE = 2

# URL of the project
URL = https://github.com/kakwa/strangle

# short summary of what the package provides
SUMMARY = Scheduled Ansible playbook runner (HTTP API and web UI)

# Long version of the summary
DESCRIPTION = strangle applies Ansible playbooks on a schedule and reports results through an HTTP API and web UI. Playbooks run inside embedded CPython worker processes; run metadata, per-host recaps and per-task traces are kept in memory or in PostgreSQL.

# License of the upstream project
LICENSE = GPLv3

# Upstream git revision to build (no release tag for 0.0.0 yet)
REVISION = 53bb79095b9c1353b19873f5e99ddcfd6d29beee

# Only build on EL 9+, Debian 13+ and Ubuntu 26.04+
SKIP = <:el:29 <:deb:23 <:ubu:226.04

# Allow network for Go module/toolchain and npm downloads
COWBUILD_BUILD_ADDITIONAL_ARGS = --use-network yes
MOCK_BUILD_ADDITIONAL_ARGS = --enable-network

###############################################################################
# Source: strangle source tarball from a git revision
###############################################################################

# Including common rules and targets
include buildenv/Makefile.common

$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST $(DIRECTORIES)
	@$(GS) -u $(URL) -o $(SOURCE_ARCHIVE) -r $(REVISION) -C $(CACHE_DIR) -m $(MANIFEST_FILE)
