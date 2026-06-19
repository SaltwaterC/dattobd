# SPDX-License-Identifier: GPL-2.0-only

#
# Copyright (C) 2019 Datto, Inc.
#

import os
from contextlib import suppress
import unittest

import kmod
import util


@unittest.skipUnless(os.geteuid() == 0, "Must be run as root")
class DeviceTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.backing_store = "/tmp/disk.img"
        cls.device = None
        cls.mount = "/tmp/dattobd"
        cls.mounted = False
        cls.loop_created = False
        cls.backing_store_created = False
        cls.module_loaded = False

        cls.kmod = kmod.Module("../src/dattobd.ko")
        cls._cleanup_stale_state()

        try:
            cls.kmod.load(debug=1)
            cls.module_loaded = True

            cls.backing_store_created = True
            util.dd("/dev/zero", cls.backing_store, 256, bs="1M")
            cls.device = util.loop_create(cls.device, cls.backing_store)
            cls.loop_created = True
            util.mkfs(cls.device)
            os.makedirs(cls.mount, exist_ok=True)
            util.mount(cls.device, cls.mount)
            cls.mounted = True
        except Exception:
            cls._cleanup()
            raise

    @classmethod
    def tearDownClass(cls):
        cls._cleanup()

    @classmethod
    def _cleanup(cls):
        if cls.mounted:
            with suppress(Exception):
                util.unmount(cls.mount)
            cls.mounted = False

        if cls.loop_created:
            with suppress(Exception):
                util.loop_destroy(cls.device)
            cls.loop_created = False

        if cls.backing_store_created:
            with suppress(Exception):
                os.unlink(cls.backing_store)
            cls.backing_store_created = False

        if cls.module_loaded:
            with suppress(Exception):
                cls.kmod.unload()
            cls.module_loaded = False

    @classmethod
    def _cleanup_stale_state(cls):
        with suppress(Exception):
            util.unmount(cls.mount)

        with suppress(Exception):
            util.loop_destroy_by_file(cls.backing_store)

        with suppress(Exception):
            os.unlink(cls.backing_store)

        with suppress(Exception):
            cls.kmod.unload()
