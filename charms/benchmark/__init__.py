import subprocess
import os
from os.path import basename
import sys
import time
import yaml
from charmhelpers.core.hookenv import (
    action_set,
    in_relation_hook,
    relation_get,
    relation_set,
    relation_ids
)

COLLECT_PROFILE_DATA = '/usr/local/bin/collect-profile-data'


class Benchmark(object):
    """
    Helper class for the `benchmark` interface.

    :param list actions: Define the actions that are also benchmarks


    Examples:

    Notify the Benchmark GUI of the actions that are benchmark-enabled,
    usually run from benchmark-relation-[joined|changed]::

        Benchmark(['memory', 'cpu', 'disk', 'smoke', 'custom'])


    From within a benchmark-enabled action::

        # Begins timing of a benchmark
        Benchmark.start()

        [... run benchmark and parse results ...]

        Benchmark.set_data({'results.transactions.value': 1096})
        Benchmark.set_data({'results.transactions.units': 'hits'})

        # Store a meta key, available via ``juju action fetch`` but not shown
        # in the Benchmark GUI
        Benchmark.set_meta('myuuid', '1b231f32-16c3-11e5-ac89-14109fd63717')

        # The higher the score, the better the benchmark
        Benchmark.set_composite_score(16.70, 'hits/sec', 'desc')

        # Finish the timing of a benchmark
        Benchmark.finish()
    """
    required_keys = ['hostname', 'port', 'graphite_port',
        'graphite_endpoint', 'api_port']

    # Class variable to store start time
    _start_time = None

    def __init__(self, benchmarks=None):
        """TODO: Implement this function"""
        if benchmarks is not None:
            # Set the benchmarks data in the relation
            if in_relation_hook():
                relation_set(benchmarks=','.join(benchmarks))
            else:
                # If not in a relation hook, set for all benchmark relations
                for relation_id in relation_ids('benchmark'):
                    relation_set(relation_id=relation_id, benchmarks=','.join(benchmarks))

    @staticmethod
    def set_data(value):
        """
        Set the key:value to be passed to ``action_set``

        :param list value: A hash containing the key and value
        """
        """TODO: Implement this function"""
        if isinstance(value, dict):
            action_set(value)

    @staticmethod
    def set_composite_score(value, units='', direction=None):
        """
        Set the composite score for a benchmark run. This is a single number
        representative of the benchmark results. This could be the most
        important metric, or an amalgamation of metric scores.
        """
        """TODO: Implement this function"""
        composite_data = {
            'meta.composite.value': value,
            'meta.composite.units': units
        }
        if direction is not None:
            composite_data['meta.composite.direction'] = direction
        action_set(composite_data)

    @staticmethod
    def set_meta(key, value):
        """TODO: Implement this function"""
        meta_key = 'meta.{}'.format(key)
        action_set({meta_key: value})

    @staticmethod
    def start():
        """TODO: Implement this function"""
        Benchmark._start_time = time.time()
        # Collect profile data if the script exists
        if os.path.exists(COLLECT_PROFILE_DATA):
            subprocess.call([COLLECT_PROFILE_DATA, 'start'])

    @staticmethod
    def finish():
        """TODO: Implement this function"""
        if Benchmark._start_time is not None:
            end_time = time.time()
            duration = end_time - Benchmark._start_time
            action_set({'meta.start': Benchmark._start_time})
            action_set({'meta.stop': end_time})
            action_set({'meta.elapsed': duration})
            Benchmark._start_time = None
        
        # Collect profile data if the script exists
        if os.path.exists(COLLECT_PROFILE_DATA):
            subprocess.call([COLLECT_PROFILE_DATA, 'stop'])
