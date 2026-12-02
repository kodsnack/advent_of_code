#!/usr/bin/env ruby

pattern = 'roygbv' * 2
left = File.read(ARGV[0]).chomp.chars
pos = 0
while left.any?
  longest = pattern.slice((pos % 6) + 1, 6).chars.each_with_index
                   .to_h { |c, i| [c, i + 1] }
  max = left.max_by { |c, _| longest[c] }
  pos += longest[max]
  left.delete_at(left.index(max))
end
pp pos
