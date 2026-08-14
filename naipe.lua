local Naipe = {}
Naipe.todos = {}


function Naipe.new(name, symbol, cor)
    local naipe = {}

    naipe.name = name
    naipe.symbol = symbol
    naipe.cor = cor

    table.insert(Naipe.todos, naipe)
    return naipe
end

function Naipe:__toString()
    return self.symbol
end

return Naipe