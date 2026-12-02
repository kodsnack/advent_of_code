#!/usr/bin/env ruby

pp File.readlines(ARGV[0], chomp: true)
       .tally.sort_by { -_2 }.first(3)
       .map(&:first).map(&:to_i).inject(:*)
