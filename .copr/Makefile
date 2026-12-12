# Used by COPR's "make_srpm" build method, which calls:
#   make -f .copr/Makefile srpm outdir=<dir> spec=<path>
# spec= may be a directory, so it is ignored.

outdir ?= $(CURDIR)/build

.PHONY: srpm
srpm:
	command -v rpmbuild >/dev/null || dnf -y install rpm-build
	rpmbuild -bs \
		--define "_sourcedir $(CURDIR)" \
		--define "_srcrpmdir $(outdir)" \
		$(CURDIR)/antigravity-builder.spec
