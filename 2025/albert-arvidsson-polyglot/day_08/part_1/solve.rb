#!/usr/bin/env ruby

boxes = File.readlines(ARGV[0], chomp: true).map { it.split(',').map(&:to_i) }
indexes = [*0...boxes.size]
map = indexes.to_h { [it, Set[it]] }
indexes
  .combination(2)
  .sort_by { |a| a.map { boxes[it] }.transpose.sum { it.inject(:-)**2 } }
  .take(ARGV[0] =~ /example_/ ? 10 : 1000)
  .each do |a, b|
  (map[b] = map[a].merge(map[b])).each { |i| map[i] = map[a] }
end
pp map.values.uniq.map(&:size).sort.uniq.reverse.take(3).inject(:*)
