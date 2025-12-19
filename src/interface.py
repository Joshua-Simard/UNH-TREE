#!/usr/bin/env python

from src.database import DatabaseManager
from src.map_maker import MapFactory
import cmd
import numpy as np


class Interface(cmd.Cmd):
    prompt = '> '
    intro = "Type 'help' for commands."

    def __init__(self):
        cmd.Cmd.__init__(self)

        self.dbm = DatabaseManager()
        self.dbm.load()
        self.mf = MapFactory(self.dbm)
        self.selected = []
        self.independent = None
        self.dependent = None

    def do_add(self, arg):
        """ Add a database with a URL.\n Usage: add <name> <url> """
        args = arg.split()
        if len(args) == 2:
            self.dbm.add(args[0], args[1])
        print("Successfully added ", arg)

    def do_rem(self, arg):
        """ Remove a database.\n Usage: rem <selection>"""
        self.dbm.remove(arg)
        print("Successfully removed ", arg)

    def do_list(self, arg):
        """ List databases\n Usage: list """
        for key, value in self.dbm:
            print(f"{'* ' if key in self.selected else ''}{key}")

    def do_select(self, arg):
        """ Select a database\n Usage: select <arg> OR select <arg> <arg> (Multi select is supported)"""
        args = arg.split()
        for i in args:
            self.selected.append(i)

    def do_unselect(self, arg):
        """ Remove database from selections.\n Usage: unselect <arg> OR unselect all"""
        if not self.selected:
            print("Nothing to unselect.")
            return
        if arg == "all":
            self.selected.clear()
            return
        self.selected.remove(arg)

    def do_set(self, arg):
        """ Define dependent/independent variable columns """
        args = arg.split()

        match args:
            case ["dependent", *rest] | ["dep", *rest]:
                self._set_dependent(rest[0])
            case ["independent", *rest] | ["indep", *rest]:
                self._set_independent(rest[0])
            case ["alias", *rest]:
                self._set_alias(rest[0], rest[1], rest[2])
            case _:
                self.default(f"set {arg}")

    def _set_dependent(self, arg):
        self.dependent = arg

    def _set_independent(self, arg):
        self.independent = arg

    def _set_alias(self, name, column, alias):
        self.dbm.add_alias(name, column, alias)

    def do_gen(self, arg):
        """ Generate graphs using selected data\n Usage: gen"""
        if not self.selected:
            print("No databases selected.")
            return

        if not self.dependent:
            print("No dependent variables defined.")
            return

        self.mf.gen_heatmap(self.selected, self.dependent)

    def do_bounds(self, arg):
        """ Define geographic bounds for the map analysis.\n Usage: bounds <lon> <lat> <radius in km>"""
        args = arg.split()
        self.mf.define_bounds(args[0], args[1], args[2])

    def do_calc(self, arg):
        """ Get the average across current bounds\n Usage: calc <arg> #Where arg is 'mean', 'median' MORE HERE"""
        print(self.mf.get_data(arg))

    def do_setsigma(self, arg):
        """ Controls the rate of blur of the Gaussian filter.\n Somewhere between 0 and 4 is reasonable.\n Usage: setsigma <value> """
        self.mf.set_sigma(arg)

    def do_setres(self, arg):
        """ Controls the size of bins on the map.\n Somewhere between 1000 and 5000 is reasonable. Lower number=higher res\n Usage: setres <value> """
        self.mf.set_resolution(arg)

    def do_quit(self, arg):
        """ Quit CLI\n Usage: quit"""
        raise SystemExit('Bye!')

    # Function Aliases
    def do_sel(self, arg):
        """ Alias for select """
        self.do_select(arg)

    def do_deselect(self, arg):
        """ Alias for unselect """
        self.do_unselect(arg)

    def do_unsel(self, arg):
        """ Alias for unselect """
        self.do_unselect(arg)

    def do_desel(self, arg):
        """ Alias for unselect """
        self.do_unselect(arg)

    def do_exit(self, arg):
        """ Alias for exit """
        self.do_quit(arg)

    def do_bye(self, arg):
        """ Alias for exit """
        self.do_quit(arg)