import unittest
from unittest.mock import patch

from worlds.Files import APProcedurePatch, AutoPatchRegister
from ..client import PokemonRBYClient
from ..rom import PokemonBlueProcedurePatch, PokemonRedProcedurePatch, PokemonYellowProcedurePatch


class TestPatchExtensions(unittest.TestCase):
    def test_registry_and_client_agree(self):
        patches = (PokemonRedProcedurePatch, PokemonBlueProcedurePatch, PokemonYellowProcedurePatch)
        self.assertEqual(tuple(cls.patch_file_ending for cls in patches), PokemonRBYClient.patch_suffix)
        for cls in patches:
            self.assertIs(AutoPatchRegister.get_handler("test" + cls.patch_file_ending), cls)
        self.assertTrue({".apred", ".apblue"}.isdisjoint(PokemonRBYClient.patch_suffix))

    def test_legacy_extensions_can_register_alongside_rby(self):
        with patch.dict(AutoPatchRegister.file_endings), patch.dict(AutoPatchRegister.patch_types):
            # The old apworld may already be installed in the test environment.
            for ending in (".apred", ".apblue"):
                if ending not in AutoPatchRegister.file_endings:
                    type("LegacyPatch", (APProcedurePatch,), {
                        "game": "Legacy " + ending,
                        "patch_file_ending": ending,
                        "result_file_ending": ".gb",
                    })
            self.test_registry_and_client_agree()
