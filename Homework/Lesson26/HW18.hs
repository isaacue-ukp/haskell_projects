module HW18 where

-- Ch24: BMF2-3
minimax :: [[Int]] -> Int
minimax = foldo minBound where
    foldo a []     = a
    foldo a (x:xs) = foldo (odot a x) xs
    odot a = foldi minBound where
        foldi b []     = b
        foldi b (c:cs) = foldi (max b (min a c)) cs

-- Ch25: BMF3-2
tailsums :: Num a => [a] -> [a]
tailsums = reverse . fst . foldr tup ([0], 0) where
    tup a (t, s) = let s' = a + s in (s' : t, s')

-- This is different from Data.List.unfoldr with the following signature:
--   unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
-- But they can be roughly seen as similar.
unfold :: (b -> Bool) -> (b -> a) -> (b -> b) -> b -> [a]
unfold p f g x = if p x then [] else f x : unfold p f g (g x)

-- Ch26: BMF4-1
merge :: (Ord a) => [a] -> [a] -> [a]
merge xs ys = unfold (== ([], [])) take renew (xs, ys) where
    take ([], (y:_))    = y
    take ((x:_), [])    = x
    take ((x:_), (y:_)) = min x y
    renew ([], (_:b))    = ([], b)
    renew ((_:a), [])    = (a, [])
    renew ((x:a), (y:b)) = if x <= y then (a, (y:b)) else ((x:a), b)

-- Ch26: BMF4-2
-- Change the following definition of fib to generate all Fibonacci
-- numbers that are less than 1,000,000.
fib :: (Int, Int) -> [Int]
fib = unfold ((> 1000000) . fst) fst (\(x, y) -> (y, x + y))
