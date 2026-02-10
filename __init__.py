# -*- coding: utf-8 -*-
"""
Demand Allocator - A QGIS Plugin
Allocates demand from house/building polygons to pipe networks.
Generates aggregated house load points and reference connection lines.

Created on: 2026-02-10
Copyright: (C) 2026 by Haqqan Uddin
Email: haqqanuddin18@gmail.com

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.
"""

__author__ = "Haqqan Uddin"
__date__ = "2026-02-10"
__copyright__ = "(C) 2026 by Haqqan Uddin"

def classFactory(iface):
    from .demand_allocator import DemandAllocator
    return DemandAllocator(iface)