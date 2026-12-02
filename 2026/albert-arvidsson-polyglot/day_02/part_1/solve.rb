#!/usr/bin/env ruby

pattern = 'roygbv' * 2
pp File.read(ARGV[0]).chomp.chars.reduce(0) { |pos, col|
  dist = pattern.slice(pos % 6, 6).index(col)
  dist = 6 if dist.zero?
  pos + dist
}
