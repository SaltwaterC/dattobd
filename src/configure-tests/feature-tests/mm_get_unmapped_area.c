// SPDX-License-Identifier: GPL-2.0-only

/*
 * Copyright (C) 2026 Datto Inc.
 */

#include "includes.h"
#include <linux/sched/mm.h>

MODULE_LICENSE("GPL");

static inline void dummy(void)
{
        mm_get_unmapped_area(current->mm, NULL, 0, PAGE_SIZE, 0, 0);
}
