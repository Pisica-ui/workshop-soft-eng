# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    def test_foo(self):
        items = [Item("foo", 0, 1)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("foo", items[0].name)

    def test_cheese(self):
        items = [Item("Aged Brie", 1, 50)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("Aged Brie", items[0].name)

    def test_concert(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", 2, 10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("Backstage passes to a TAFKAL80ETC concert", items[0].name)

    def test_foo2(self):
        items = [Item("foo", -1, 10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("foo", items[0].name)
    
    def test_concert2(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", -1, 10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("Backstage passes to a TAFKAL80ETC concert", items[0].name)

    def test_cheese2(self):
        items = [Item("Aged Brie", -1, 10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        repr(items)
        self.assertEqual("Aged Brie", items[0].name)
        
if __name__ == '__main__':
    unittest.main()
