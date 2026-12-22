module HW17 where

-- Ch24: BMF2-2
lsp :: (a -> Bool) -> [a] -> [a]
lsp p l = reduce select (scanl step [] l) where
    reduce _ [] = []
    reduce op (a : as) = op a (reduce op as)

    select x y = let (lx, ly)= (length x, length y) in
        if lx > ly then x else y

    step cur x = if p x then cur ++ [x] else []

-- It is mostly obvious that the final program is linear in the number of
-- calculations of p. If you wish, you may include a brief natural language
-- proof.
