#!/usr/bin/env ruby

pp File.readlines(ARGV[0], chomp: true)
       .map(&:to_i).group_by(&:itself).sort_by { |_, v| -v.size }
       .first(3).map(&:first).flatten.inject(:*)
