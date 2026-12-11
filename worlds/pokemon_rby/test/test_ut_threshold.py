import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from .. import PokemonRBYWorld


class TestTrackerPokedexThreshold(unittest.TestCase):
    def make_world(self, total=None):
        world = SimpleNamespace(
            ut=True, player=1, progression_pokemon_locations=[],
            options=SimpleNamespace(elite_four_pokedex_condition=SimpleNamespace(value=96, total=0)),
            multiworld=SimpleNamespace(get_locations=lambda player: []),
            calculate_elite_four_pokedex_total=Mock(),
        )
        if total is not None:
            world.elite_four_pokedex_total = total
        return world

    def test_authoritative_threshold_including_zero(self):
        for total in (0, 144, 151):
            with self.subTest(total=total), patch('worlds.pokemon_rby.verify_hm_moves'):
                world = self.make_world(total)
                PokemonRBYWorld.generate_basic(world)
                self.assertEqual(total, world.options.elite_four_pokedex_condition.total)
                world.calculate_elite_four_pokedex_total.assert_not_called()

    def test_old_slot_data_recalculates(self):
        with patch('worlds.pokemon_rby.verify_hm_moves'):
            world = self.make_world()
            PokemonRBYWorld.generate_basic(world)
            world.calculate_elite_four_pokedex_total.assert_called_once_with()

    def test_normal_generation_does_not_restore_tracker_threshold(self):
        with patch('worlds.pokemon_rby.verify_hm_moves'):
            world = self.make_world(144)
            world.ut = False
            world.multiworld.get_regions = lambda player: []
            PokemonRBYWorld.generate_basic(world)
            self.assertEqual(0, world.options.elite_four_pokedex_condition.total)
            world.calculate_elite_four_pokedex_total.assert_not_called()
