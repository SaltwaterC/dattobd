# SPDX-License-Identifier: GPL-2.0-only

OBJ := $(TEST).o
SRC := $(TEST).c

obj-m := $(OBJ)

KERNELVERSION ?= $(shell uname -r)
KDIR := /lib/modules/$(KERNELVERSION)/build
PWD := $(shell pwd)
SRC_INCLUDE_DIR := $(abspath $(PWD)/../..)
EXTRA_CFLAGS := -g -Werror -I$(src)/../..
BUILDDIR ?= $(PWD)/build/$(TEST)
BUILDDIR_MAKEFILE ?= $(BUILDDIR)/Makefile
BUILDDIR_KBUILD ?= $(BUILDDIR)/Kbuild
BUILDDIR_SOURCE ?= $(BUILDDIR)/$(SRC)
BUILDDIR_INCLUDES ?= $(BUILDDIR)/includes.h

default: $(BUILDDIR_KBUILD)
	$(MAKE) -C $(KDIR) M=$(BUILDDIR) src=$(PWD) $(OBJ)

$(BUILDDIR):
	mkdir -p "$@"

$(BUILDDIR_MAKEFILE): $(BUILDDIR)
	printf '%s\n' 'obj-m := $(OBJ)' 'ccflags-y += -g -Werror -I$(SRC_INCLUDE_DIR)' > "$@"

$(BUILDDIR_KBUILD): $(BUILDDIR_MAKEFILE)
	cp "$(BUILDDIR_MAKEFILE)" "$@"
	ln -sf $(PWD)/$(SRC) $(BUILDDIR_SOURCE)
	ln -sf $(SRC_INCLUDE_DIR)/includes.h $(BUILDDIR_INCLUDES)

clean:
	if [ -n "$(TEST)" ]; then \
		$(MAKE) -C $(KDIR) M=$(BUILDDIR) src=$(PWD) clean; \
	else \
		rm -rf "$(PWD)/build"; \
	fi
