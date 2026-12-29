local DbOption = require("Options.DbOption")

return {
	placeholder = DbOption.new():setValue(false):checkbox(),
}
