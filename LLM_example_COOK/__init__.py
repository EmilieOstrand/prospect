{
  "input_mode": "synthetic_demo",
  "paper_doi": "10.5194/hess-28-2831-2024",
  "scores": [
    {
      "expert": "LLM Expert 1",
      "statistical_accuracy": 0.2894161898032101,
      "information_all": 0.33963722591583995,
      "information_seed": 0.241404870841758,
      "combined_unthresholded": 0.06986647791895766,
      "combined_score": 0.06986647791895766,
      "bin_below_q05": 0,
      "bin_q05_q50": 3,
      "bin_q50_q95": 7,
      "bin_above_q95": 0,
      "weight": 0.9892847737909047
    },
    {
      "expert": "LLM Expert 2",
      "statistical_accuracy": 0.0011500737997881512,
      "information_all": 0.6809806643123542,
      "information_seed": 0.6398134830402536,
      "combined_unthresholded": 0.0007358327235957964,
      "combined_score": 0.0007358327235957964,
      "bin_below_q05": 0,
      "bin_q05_q50": 0,
      "bin_q50_q95": 10,
      "bin_above_q95": 0,
      "weight": 0.010419132768576136
    },
    {
      "expert": "LLM Expert 3",
      "statistical_accuracy": 0.0011500737997881512,
      "information_all": 0.08840916116156945,
      "information_seed": 0.018182374645916436,
      "combined_unthresholded": 2.0911072698200856e-05,
      "combined_score": 2.0911072698200856e-05,
      "bin_below_q05": 0,
      "bin_q05_q50": 10,
      "bin_q50_q95": 0,
      "bin_above_q95": 0,
      "weight": 0.0002960934405189411
    }
  ],
  "dm_scores": [
    {
      "name": "LLM GL_all",
      "statistical_accuracy": 0.2894161898032101,
      "information_all": 0.34010907455275147,
      "information_seed": 0.24349911018197634,
      "combined_score": 0.07047258468933963,
      "bin_below_q05": 0,
      "bin_q05_q50": 3,
      "bin_q50_q95": 7,
      "bin_above_q95": 0
    },
    {
      "name": "LLM EQ",
      "statistical_accuracy": 0.0011500737997881512,
      "information_all": 0.20611231568173477,
      "information_seed": 0.19609492965959263,
      "combined_score": 0.00022552364087279793,
      "bin_below_q05": 0,
      "bin_q05_q50": 0,
      "bin_q50_q95": 10,
      "bin_above_q95": 0
    },
    {
      "name": "LLM GL_opt",
      "statistical_accuracy": 0.2894161898032101,
      "information_all": 0.34010907455275147,
      "information_seed": 0.24349911018197634,
      "combined_score": 0.07047258468933963,
      "bin_below_q05": 0,
      "bin_q05_q50": 3,
      "bin_q50_q95": 7,
      "bin_above_q95": 0
    },
    {
      "name": "LLM GL_0.05",
      "statistical_accuracy": 0.2894161898032101,
      "information_all": 0.33963623039628676,
      "information_seed": 0.24140372922611975,
      "combined_score": 0.06986614751690941,
      "bin_below_q05": 0,
      "bin_q05_q50": 3,
      "bin_q50_q95": 7,
      "bin_above_q95": 0
    }
  ],
  "weights": {
    "LLM GL_all": {
      "LLM Expert 1": 0.9892847737909047,
      "LLM Expert 2": 0.010419132768576136,
      "LLM Expert 3": 0.0002960934405189411
    },
    "LLM EQ": {
      "LLM Expert 1": 0.3333333333333333,
      "LLM Expert 2": 0.3333333333333333,
      "LLM Expert 3": 0.3333333333333333
    },
    "LLM GL_opt": {
      "LLM Expert 1": 0.9892847737909047,
      "LLM Expert 2": 0.010419132768576136,
      "LLM Expert 3": 0.0002960934405189411
    },
    "LLM GL_0.05": {
      "LLM Expert 1": 1.0,
      "LLM Expert 2": 0.0,
      "LLM Expert 3": 0.0
    }
  },
  "optimized_alpha": 0.0,
  "target_dm_quantiles": [
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_CHAUDFONTAINE",
      "q05": 338.7925555516961,
      "q50": 750.293060314155,
      "q95": 1165.314458689933,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_CHOOZ",
      "q05": 1058.7612689319515,
      "q50": 2344.6931247224356,
      "q95": 3641.6079770284737,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_GENDRON",
      "q05": 319.582618823899,
      "q50": 707.7225177659689,
      "q95": 1099.1709394830307,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_MARTINRIVE",
      "q05": 381.14162499565816,
      "q50": 844.0796928534245,
      "q95": 1310.978766026174,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_SALZINNES",
      "q05": 334.9142789478621,
      "q50": 741.6886414938316,
      "q95": 1151.9372172232927,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_TABREUX",
      "q05": 573.0446958221636,
      "q50": 1269.0196870286338,
      "q95": 1970.9272018316408,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_MEMBRE",
      "q05": 455.2524965225918,
      "q50": 1008.206299797146,
      "q95": 1565.891303864597,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_STAH",
      "q05": 442.95114312459185,
      "q50": 980.9430419757128,
      "q95": 1523.5298679404839,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_MEERSSEN",
      "q05": 165.30135456408564,
      "q50": 366.0633712582597,
      "q95": 568.5366928360501,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "T1000_GOCH",
      "q05": 100.5790399294098,
      "q50": 222.7432522807648,
      "q95": 345.95272992357377,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_BORGHAREN_T10",
      "q05": 0.6406665260087503,
      "q50": 0.8611229680877363,
      "q95": 1.1026298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_BORGHAREN_T1000",
      "q05": 0.6006665260087503,
      "q50": 0.8211229680877362,
      "q95": 1.0626298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_ROERMOND_T10",
      "q05": 0.6906665260087502,
      "q50": 0.9111229680877363,
      "q95": 1.1526298794151821,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_ROERMOND_T1000",
      "q05": 0.6506665260087503,
      "q50": 0.8711229680877363,
      "q95": 1.1126298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_GENNEP_T10",
      "q05": 0.7406665260087502,
      "q50": 0.9611229680877362,
      "q95": 1.2026298794151824,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_all",
      "item_id": "FACTOR_GENNEP_T1000",
      "q05": 0.7006665260087502,
      "q50": 0.9211229680877363,
      "q95": 1.1626298794151821,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_CHAUDFONTAINE",
      "q05": 324.447463703242,
      "q50": 706.2970834174138,
      "q95": 1453.3900119386524,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_CHOOZ",
      "q05": 1014.454343856798,
      "q50": 2208.3533483321266,
      "q95": 4537.09123627022,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_GENDRON",
      "q05": 306.35945601602094,
      "q50": 666.902936096323,
      "q95": 1368.0835748875295,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_MARTINRIVE",
      "q05": 365.00339666614735,
      "q50": 794.5842188445905,
      "q95": 1635.063763430984,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_SALZINNES",
      "q05": 320.8988230567422,
      "q50": 698.5607530438359,
      "q95": 1435.2023298405804,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_TABREUX",
      "q05": 549.3341969942444,
      "q50": 1195.8259543796134,
      "q95": 2453.1153756603985,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_MEMBRE",
      "q05": 435.97627935123154,
      "q50": 949.08670584215,
      "q95": 1952.9928285425638,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_STAH",
      "q05": 424.41457242988474,
      "q50": 923.9029314450734,
      "q95": 1898.1708233375414,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_MEERSSEN",
      "q05": 158.46178759449356,
      "q50": 344.9497945325808,
      "q95": 707.6294352866533,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "T1000_GOCH",
      "q05": 96.32034078689999,
      "q50": 209.68194663954472,
      "q95": 431.47515979428744,
      "unit": "m3/s"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_BORGHAREN_T10",
      "q05": 0.7093664491767657,
      "q50": 0.9820179701555706,
      "q95": 1.2662356402485997,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_BORGHAREN_T1000",
      "q05": 0.6693664491767657,
      "q50": 0.9420179701555705,
      "q95": 1.2262356402485997,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_ROERMOND_T10",
      "q05": 0.7593664491767657,
      "q50": 1.0320179701555705,
      "q95": 1.3162356402485995,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_ROERMOND_T1000",
      "q05": 0.7193664491767657,
      "q50": 0.9920179701555706,
      "q95": 1.2762356402485995,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_GENNEP_T10",
      "q05": 0.8093664491767657,
      "q50": 1.0820179701555706,
      "q95": 1.3662356402485996,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM EQ",
      "item_id": "FACTOR_GENNEP_T1000",
      "q05": 0.7693664491767657,
      "q50": 1.0420179701555705,
      "q95": 1.3262356402485995,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_CHAUDFONTAINE",
      "q05": 338.7925555516961,
      "q50": 750.293060314155,
      "q95": 1165.314458689933,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_CHOOZ",
      "q05": 1058.7612689319515,
      "q50": 2344.6931247224356,
      "q95": 3641.6079770284737,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_GENDRON",
      "q05": 319.582618823899,
      "q50": 707.7225177659689,
      "q95": 1099.1709394830307,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_MARTINRIVE",
      "q05": 381.14162499565816,
      "q50": 844.0796928534245,
      "q95": 1310.978766026174,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_SALZINNES",
      "q05": 334.9142789478621,
      "q50": 741.6886414938316,
      "q95": 1151.9372172232927,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_TABREUX",
      "q05": 573.0446958221636,
      "q50": 1269.0196870286338,
      "q95": 1970.9272018316408,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_MEMBRE",
      "q05": 455.2524965225918,
      "q50": 1008.206299797146,
      "q95": 1565.891303864597,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_STAH",
      "q05": 442.95114312459185,
      "q50": 980.9430419757128,
      "q95": 1523.5298679404839,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_MEERSSEN",
      "q05": 165.30135456408564,
      "q50": 366.0633712582597,
      "q95": 568.5366928360501,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "T1000_GOCH",
      "q05": 100.5790399294098,
      "q50": 222.7432522807648,
      "q95": 345.95272992357377,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_BORGHAREN_T10",
      "q05": 0.6406665260087503,
      "q50": 0.8611229680877363,
      "q95": 1.1026298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_BORGHAREN_T1000",
      "q05": 0.6006665260087503,
      "q50": 0.8211229680877362,
      "q95": 1.0626298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_ROERMOND_T10",
      "q05": 0.6906665260087502,
      "q50": 0.9111229680877363,
      "q95": 1.1526298794151821,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_ROERMOND_T1000",
      "q05": 0.6506665260087503,
      "q50": 0.8711229680877363,
      "q95": 1.1126298794151823,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_GENNEP_T10",
      "q05": 0.7406665260087502,
      "q50": 0.9611229680877362,
      "q95": 1.2026298794151824,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_opt",
      "item_id": "FACTOR_GENNEP_T1000",
      "q05": 0.7006665260087502,
      "q50": 0.9211229680877363,
      "q95": 1.1626298794151821,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_CHAUDFONTAINE",
      "q05": 338.6873706316019,
      "q50": 752.6399999999999,
      "q95": 1166.592629368398,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_CHOOZ",
      "q05": 1058.3980332237563,
      "q50": 2352.0,
      "q95": 3645.601966776244,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_GENDRON",
      "q05": 319.46340635468067,
      "q50": 709.92,
      "q95": 1100.3765936453196,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_MARTINRIVE",
      "q05": 381.0232919605521,
      "q50": 846.7199999999999,
      "q95": 1312.4167080394477,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_SALZINNES",
      "q05": 334.79937785649423,
      "q50": 743.9999999999999,
      "q95": 1153.2006221435058,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_TABREUX",
      "q05": 572.8309355325308,
      "q50": 1272.96,
      "q95": 1973.089064467469,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_MEMBRE",
      "q05": 455.11115428621514,
      "q50": 1011.36,
      "q95": 1567.6088457137846,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_STAH",
      "q05": 442.7991771650408,
      "q50": 984.0,
      "q95": 1525.2008228349594,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_MEERSSEN",
      "q05": 165.23969294207618,
      "q50": 367.19999999999993,
      "q95": 569.1603070579237,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "T1000_GOCH",
      "q05": 100.54781315625684,
      "q50": 223.44,
      "q95": 346.3321868437431,
      "unit": "m3/s"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_BORGHAREN_T10",
      "q05": 0.6399998082376727,
      "q50": 0.8600000175981701,
      "q95": 1.1000000956216156,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_BORGHAREN_T1000",
      "q05": 0.5999998082376726,
      "q50": 0.8200000175981701,
      "q95": 1.0600000956216156,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_ROERMOND_T10",
      "q05": 0.6899998082376726,
      "q50": 0.9100000175981702,
      "q95": 1.1500000956216154,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_ROERMOND_T1000",
      "q05": 0.6499998082376727,
      "q50": 0.8700000175981701,
      "q95": 1.1100000956216156,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_GENNEP_T10",
      "q05": 0.7399998082376725,
      "q50": 0.9600000175981701,
      "q95": 1.2000000956216152,
      "unit": "dimensionless"
    },
    {
      "dm": "LLM GL_0.05",
      "item_id": "FACTOR_GENNEP_T1000",
      "q05": 0.6999998082376726,
      "q50": 0.9200000175981702,
      "q95": 1.1600000956216154,
      "unit": "dimensionless"
    }
  ]
}