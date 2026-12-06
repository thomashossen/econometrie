"""Bibliographie des cours d'économétrie, de data mining et d'économétrie appliquée : même traitement
que le cours d'intelligence artificielle (ia_source.BIBLIO, biblio_ia1).

- chaque référence est vérifiée (auteurs, année, revue, volume, pages) et liée à sa source quand elle
  existe en ligne (DOI de préférence) ; les ouvrages sans source en ligne restent sans lien ;
- les appels dans le texte deviennent des \\citet (« Auteur (année) » lié) ; les noms de tests formés
  sur ceux des auteurs (« test de Durbin-Watson (1950) ») deviennent des \\citeforme{clé}{Durbin-Watson},
  rendus « Durbin-Watson (1950) » liés à l'article d'origine ;
- la page de présentation de chaque cours se termine par la liste des références citées.

Corrections apportées au passage : Box et Pierce (1970), et non 1950 ; Winer, Brown et Michels (1991),
dans cet ordre ; l'indice de conditionnement est dû à Belsley, Kuh et Welsch (1980).
"""
import re

# clé : (auteur(s) cité(s), année, adresse ou None, référence complète)
ENTREES = {
    # --- économétrie ---
    'Belsley1980': ('Belsley, Kuh et Welsch', '1980', 'https://doi.org/10.1002/0471725153',
                    'Belsley, D. A., Kuh, E. et Welsch, R. E. (1980). Regression diagnostics: identifying influential data and sources of collinearity. Wiley.'),
    'BoxPierce1970': ('Box et Pierce', '1970', 'https://doi.org/10.1080/01621459.1970.10481180',
                      'Box, G. E. P. et Pierce, D. A. (1970). Distribution of residual autocorrelations in autoregressive-integrated moving average time series models. Journal of the American Statistical Association, 65(332), 1509-1526.'),
    'Breusch1978': ('Breusch', '1978', 'https://doi.org/10.1111/j.1467-8454.1978.tb00635.x',
                    'Breusch, T. S. (1978). Testing for autocorrelation in dynamic linear models. Australian Economic Papers, 17(31), 334-355.'),
    'BreuschPagan1979': ('Breusch et Pagan', '1979', 'https://doi.org/10.2307/1911963',
                         'Breusch, T. S. et Pagan, A. R. (1979). A simple test for heteroscedasticity and random coefficient variation. Econometrica, 47(5), 1287-1294.'),
    'Card1999': ('Card', '1999', 'https://davidcard.berkeley.edu/papers/causal_educ_earnings.pdf',
                 'Card, D. (1999). The causal effect of education on earnings. Dans O. Ashenfelter et D. Card (dir.), Handbook of labor economics (vol. 3A, p. 1801-1863). Elsevier.'),
    'BrownDurbinEvans1975': ('Brown, Durbin et Evans', '1975', 'https://doi.org/10.1111/j.2517-6161.1975.tb01532.x',
                             'Brown, R. L., Durbin, J. et Evans, J. M. (1975). Techniques for testing the constancy of regression relationships over time. Journal of the Royal Statistical Society: Series B (Methodological), 37(2), 149-192.'),
    'Chow1960': ('Chow', '1960', 'https://doi.org/10.2307/1910133',
                 'Chow, G. C. (1960). Tests of equality between sets of coefficients in two linear regressions. Econometrica, 28(3), 591-605.'),
    'Cohen1992': ('Cohen', '1992', 'https://doi.org/10.1037/0033-2909.112.1.155',
                  'Cohen, J. (1992). A power primer. Psychological Bulletin, 112(1), 155-159.'),
    'Durbin1970': ('Durbin', '1970', 'https://doi.org/10.2307/1909547',
                   'Durbin, J. (1970). Testing for serial correlation in least-squares regression when some of the regressors are lagged dependent variables. Econometrica, 38(3), 410-421.'),
    'DurbinWatson1950': ('Durbin et Watson', '1950', 'https://doi.org/10.1093/biomet/37.3-4.409',
                         'Durbin, J. et Watson, G. S. (1950). Testing for serial correlation in least squares regression. I. Biometrika, 37(3-4), 409-428.'),
    'FarrarGlauber1967': ('Farrar et Glauber', '1967', 'https://doi.org/10.2307/1937887',
                          'Farrar, D. E. et Glauber, R. R. (1967). Multicollinearity in regression analysis: the problem revisited. Review of Economics and Statistics, 49(1), 92-107.'),
    'Godfrey1978': ('Godfrey', '1978', 'https://doi.org/10.2307/1913829',
                    'Godfrey, L. G. (1978). Testing against general autoregressive and moving average error models when the regressors include lagged dependent variables. Econometrica, 46(6), 1293-1301.'),
    'GoldfeldQuandt1965': ('Goldfeld et Quandt', '1965', 'https://doi.org/10.1080/01621459.1965.10480811',
                           'Goldfeld, S. M. et Quandt, R. E. (1965). Some tests for homoscedasticity. Journal of the American Statistical Association, 60(310), 539-547.'),
    'Hausman1978': ('Hausman', '1978', 'https://doi.org/10.2307/1913827',
                    'Hausman, J. A. (1978). Specification tests in econometrics. Econometrica, 46(6), 1251-1271.'),
    'LjungBox1978': ('Ljung et Box', '1978', 'https://doi.org/10.1093/biomet/65.2.297',
                     'Ljung, G. M. et Box, G. E. P. (1978). On a measure of lack of fit in time series models. Biometrika, 65(2), 297-303.'),
    'NeweyWest1987': ('Newey et West', '1987', 'https://doi.org/10.2307/1913610',
                      'Newey, W. K. et West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica, 55(3), 703-708.'),
    'Rubin1986': ('Rubin', '1986', 'https://doi.org/10.2307/2289065',
                  'Rubin, D. B. (1986). Comment: which ifs have causal answers. Journal of the American Statistical Association, 81(396), 961-962.'),
    'White1980': ('White', '1980', 'https://doi.org/10.2307/1912934',
                  'White, H. (1980). A heteroskedasticity-consistent covariance matrix estimator and a direct test for heteroskedasticity. Econometrica, 48(4), 817-838.'),
    # --- séries temporelles (chapitre 6) ---
    'Bollerslev1986': ('Bollerslev', '1986', 'https://doi.org/10.1016/0304-4076(86)90063-1',
                       'Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. Journal of Econometrics, 31(3), 307-327.'),
    'BoxJenkins1970': ('Box et Jenkins', '1970', None,
                       'Box, G. E. P. et Jenkins, G. M. (1970). Time series analysis: forecasting and control. Holden-Day.'),
    'DickeyFuller1979': ('Dickey et Fuller', '1979', 'https://doi.org/10.1080/01621459.1979.10482531',
                         'Dickey, D. A. et Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. Journal of the American Statistical Association, 74(366a), 427-431.'),
    'Engle1982': ('Engle', '1982', 'https://doi.org/10.2307/1912773',
                  'Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica, 50(4), 987-1007.'),
    'EngleGranger1987': ('Engle et Granger', '1987', 'https://doi.org/10.2307/1913236',
                         'Engle, R. F. et Granger, C. W. J. (1987). Co-integration and error correction: representation, estimation, and testing. Econometrica, 55(2), 251-276.'),
    'Granger1969': ('Granger', '1969', 'https://doi.org/10.2307/1912791',
                    'Granger, C. W. J. (1969). Investigating causal relations by econometric models and cross-spectral methods. Econometrica, 37(3), 424-438.'),
    'GrangerNewbold1974': ('Granger et Newbold', '1974', 'https://doi.org/10.1016/0304-4076(74)90034-7',
                           'Granger, C. W. J. et Newbold, P. (1974). Spurious regressions in econometrics. Journal of Econometrics, 2(2), 111-120.'),
    'Johansen1988': ('Johansen', '1988', 'https://doi.org/10.1016/0165-1889(88)90041-3',
                     'Johansen, S. (1988). Statistical analysis of cointegration vectors. Journal of Economic Dynamics and Control, 12(2-3), 231-254.'),
    'KPSS1992': ('Kwiatkowski et al.', '1992', 'https://doi.org/10.1016/0304-4076(92)90104-Y',
                 'Kwiatkowski, D., Phillips, P. C. B., Schmidt, P. et Shin, Y. (1992). Testing the null hypothesis of stationarity against the alternative of a unit root: how sure are we that economic time series have a unit root? Journal of Econometrics, 54(1-3), 159-178.'),
    'MacKinnon2010': ('MacKinnon', '2010', 'https://ageconsearch.umn.edu/record/273723/files/qed_wp_1227.pdf',
                      'MacKinnon, J. G. (2010). Critical values for cointegration tests. Queen’s Economics Department Working Paper 1227, Queen’s University.'),
    'Phillips1986': ('Phillips', '1986', 'https://doi.org/10.1016/0304-4076(86)90001-1',
                     'Phillips, P. C. B. (1986). Understanding spurious regressions in econometrics. Journal of Econometrics, 33(3), 311-340.'),
    'SaidDickey1984': ('Said et Dickey', '1984', 'https://doi.org/10.1093/biomet/71.3.599',
                       'Said, S. E. et Dickey, D. A. (1984). Testing for unit roots in autoregressive-moving average models of unknown order. Biometrika, 71(3), 599-607.'),
    'Sims1980': ('Sims', '1980', 'https://doi.org/10.2307/1912017',
                 'Sims, C. A. (1980). Macroeconomics and reality. Econometrica, 48(1), 1-48.'),
    'Wold1938': ('Wold', '1938', None,
                 'Wold, H. (1938). A study in the analysis of stationary time series. Almqvist et Wiksell.'),
    # --- data mining ---
    'ArthurVassilvitskii2007': ('Arthur et Vassilvitskii', '2007', 'https://dl.acm.org/doi/10.5555/1283383.1283494',
                                'Arthur, D. et Vassilvitskii, S. (2007). k-means++: the advantages of careful seeding. Dans Proceedings of the Eighteenth Annual ACM-SIAM Symposium on Discrete Algorithms (p. 1027-1035). SIAM.'),
    'HartiganWong1979': ('Hartigan et Wong', '1979', 'https://doi.org/10.2307/2346830',
                         'Hartigan, J. A. et Wong, M. A. (1979). Algorithm AS 136: a k-means clustering algorithm. Journal of the Royal Statistical Society, Series C (Applied Statistics), 28(1), 100-108.'),
    'Lloyd1982': ('Lloyd', '1982', 'https://doi.org/10.1109/TIT.1982.1056489',
                  'Lloyd, S. P. (1982). Least squares quantization in PCM. IEEE Transactions on Information Theory, 28(2), 129-137.'),
    'MacQueen1967': ('MacQueen', '1967', 'https://projecteuclid.org/euclid.bsmsp/1200512992',
                     'MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. Dans L. M. Le Cam et J. Neyman (dir.), Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability (vol. 1, p. 281-297). University of California Press.'),
    'Johnson1967': ('Johnson', '1967', 'https://doi.org/10.1007/BF02289588',
                    'Johnson, S. C. (1967). Hierarchical clustering schemes. Psychometrika, 32(3), 241-254.'),
    'Levene1960': ('Levene', '1960', None,
                   'Levene, H. (1960). Robust tests for equality of variances. Dans I. Olkin et al. (dir.), Contributions to probability and statistics: essays in honor of Harold Hotelling (p. 278-292). Stanford University Press.'),
    'Vapnik1995': ('Vapnik', '1995', 'https://doi.org/10.1007/978-1-4757-2440-0',
                   'Vapnik, V. N. (1995). The nature of statistical learning theory. Springer.'),
    'Cook1977': ('Cook', '1977', 'https://doi.org/10.1080/00401706.1977.10489493',
                 'Cook, R. D. (1977). Detection of influential observation in linear regression. Technometrics, 19(1), 15-18.'),
    'JarqueBera1980': ('Jarque et Bera', '1980', 'https://doi.org/10.1016/0165-1765(80)90024-5',
                       'Jarque, C. M. et Bera, A. K. (1980). Efficient tests for normality, homoscedasticity and serial independence of regression residuals. Economics Letters, 6(3), 255-259.'),
    'Ramsey1969': ('Ramsey', '1969', 'https://doi.org/10.1111/j.2517-6161.1969.tb00796.x',
                   'Ramsey, J. B. (1969). Tests for specification errors in classical linear least-squares regression analysis. Journal of the Royal Statistical Society, Series B (Methodological), 31(2), 350-371.'),
    'Tibshirani1996': ('Tibshirani', '1996', 'https://doi.org/10.1111/j.2517-6161.1996.tb02080.x',
                       'Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. Journal of the Royal Statistical Society, Series B (Methodological), 58(1), 267-288.'),
    'Hansen1982': ('Hansen', '1982', 'https://doi.org/10.2307/1912775',
                   'Hansen, L. P. (1982). Large sample properties of generalized method of moments estimators. Econometrica, 50(4), 1029-1054.'),
    'McFadden1974': ('McFadden', '1974', None,
                     'McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. Dans P. Zarembka (dir.), Frontiers in econometrics (p. 105-142). Academic Press.'),
    'McCullagh1980': ('McCullagh', '1980', 'https://doi.org/10.1111/j.2517-6161.1980.tb01109.x',
                      'McCullagh, P. (1980). Regression models for ordinal data. Journal of the Royal Statistical Society, Series B (Methodological), 42(2), 109-142.'),
    'Fisher1936': ('Fisher', '1936', 'https://doi.org/10.1111/j.1469-1809.1936.tb02137.x',
                   'Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics, 7(2), 179-188.'),
    'ZouHastie2005': ('Zou et Hastie', '2005', 'https://doi.org/10.1111/j.1467-9868.2005.00503.x',
                      'Zou, H. et Hastie, T. (2005). Regularization and variable selection via the elastic net. Journal of the Royal Statistical Society, Series B (Statistical Methodology), 67(2), 301-320.'),
    'Ester1996': ('Ester et al.', '1996', None,
                  'Ester, M., Kriegel, H.-P., Sander, J. et Xu, X. (1996). A density-based algorithm for discovering clusters in large spatial databases with noise. Dans Proceedings of the Second International Conference on Knowledge Discovery and Data Mining (p. 226-231). AAAI Press.'),
    'Agrawal1993': ('Agrawal, Imieliński et Swami', '1993', 'https://doi.org/10.1145/170035.170072',
                    'Agrawal, R., Imieliński, T. et Swami, A. (1993). Mining association rules between sets of items in large databases. Dans Proceedings of the 1993 ACM SIGMOD International Conference on Management of Data (p. 207-216). ACM.'),
    'KaufmanRousseeuw1990': ('Kaufman et Rousseeuw', '1990', 'https://doi.org/10.1002/9780470316801',
                             'Kaufman, L. et Rousseeuw, P. J. (1990). Finding groups in data: an introduction to cluster analysis. Wiley.'),
    'Rousseeuw1987': ('Rousseeuw', '1987', 'https://doi.org/10.1016/0377-0427(87)90125-7',
                      'Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53-65.'),
    # --- économétrie, chapitre 7 : compléments ---
    'CameronTrivedi1986': ('Cameron et Trivedi', '1986', 'https://doi.org/10.1002/jae.3950010104',
                           'Cameron, A. C. et Trivedi, P. K. (1986). Econometric models based on count data: comparisons and applications of some estimators and tests. Journal of Applied Econometrics, 1(1), 29-53.'),
    'CameronTrivedi1990': ('Cameron et Trivedi', '1990', 'https://doi.org/10.1016/0304-4076(90)90014-K',
                           'Cameron, A. C. et Trivedi, P. K. (1990). Regression-based tests for overdispersion in the Poisson model. Journal of Econometrics, 46(3), 347-364.'),
    'Efron1979': ('Efron', '1979', 'https://doi.org/10.1214/aos/1176344552',
                  'Efron, B. (1979). Bootstrap methods: another look at the jackknife. The Annals of Statistics, 7(1), 1-26.'),
    'Fair1978': ('Fair', '1978', 'https://doi.org/10.1086/260646',
                 'Fair, R. C. (1978). A theory of extramarital affairs. Journal of Political Economy, 86(1), 45-61.'),
    'Gourieroux1984': ('Gouriéroux, Monfort et Trognon', '1984', 'https://doi.org/10.2307/1913472',
                       'Gouriéroux, C., Monfort, A. et Trognon, A. (1984). Pseudo maximum likelihood methods: applications to Poisson models. Econometrica, 52(3), 701-720.'),
    'McDonaldMoffitt1980': ('McDonald et Moffitt', '1980', 'https://doi.org/10.2307/1924766',
                            'McDonald, J. F. et Moffitt, R. A. (1980). The uses of Tobit analysis. The Review of Economics and Statistics, 62(2), 318-321.'),
    'Heckman1979': ('Heckman', '1979', 'https://doi.org/10.2307/1912352',
                    'Heckman, J. J. (1979). Sample selection bias as a specification error. Econometrica, 47(1), 153-161.'),
    'KoenkerBassett1978': ('Koenker et Bassett', '1978', 'https://doi.org/10.2307/1913643',
                           'Koenker, R. et Bassett, G. (1978). Regression quantiles. Econometrica, 46(1), 33-50.'),
    'KoenkerBassett1982': ('Koenker et Bassett', '1982', 'https://doi.org/10.2307/1912528',
                           'Koenker, R. et Bassett, G. (1982). Robust tests for heteroscedasticity based on regression quantiles. Econometrica, 50(1), 43-61.'),
    'Mroz1987': ('Mroz', '1987', 'https://doi.org/10.2307/1911029',
                 'Mroz, T. A. (1987). The sensitivity of an empirical model of married women\'s hours of work to economic and statistical assumptions. Econometrica, 55(4), 765-799.'),
    'KaplanMeier1958': ('Kaplan et Meier', '1958', 'https://doi.org/10.1080/01621459.1958.10501452',
                        'Kaplan, E. L. et Meier, P. (1958). Nonparametric estimation from incomplete observations. Journal of the American Statistical Association, 53(282), 457-481.'),
    'Cox1972': ('Cox', '1972', 'https://doi.org/10.1111/j.2517-6161.1972.tb00899.x',
                'Cox, D. R. (1972). Regression models and life-tables. Journal of the Royal Statistical Society: Series B (Methodological), 34(2), 187-220.'),
    'Holt1957': ('Holt', '1957', 'https://doi.org/10.1016/j.ijforecast.2003.09.015',
                 'Holt, C. C. (1957). Forecasting seasonals and trends by exponentially weighted moving averages. ONR Memorandum 52, Carnegie Institute of Technology. Réédité dans International Journal of Forecasting, 20(1), 5-10, 2004.'),
    'Winters1960': ('Winters', '1960', 'https://doi.org/10.1287/mnsc.6.3.324',
                    'Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. Management Science, 6(3), 324-342.'),
    'Tobin1958': ('Tobin', '1958', 'https://doi.org/10.2307/1907382',
                  'Tobin, J. (1958). Estimation of relationships for limited dependent variables. Econometrica, 26(1), 24-36.'),
    # --- économétrie appliquée, chapitre 4 : méthodes quasi expérimentales ---
    'Abadie2010': ('Abadie, Diamond et Hainmueller', '2010', 'https://doi.org/10.1198/jasa.2009.ap08746',
                   'Abadie, A., Diamond, A. et Hainmueller, J. (2010). Synthetic control methods for comparative case studies: estimating the effect of California\'s tobacco control program. Journal of the American Statistical Association, 105(490), 493-505.'),
    'AbadieGardeazabal2003': ('Abadie et Gardeazabal', '2003', 'https://doi.org/10.1257/000282803321455188',
                              'Abadie, A. et Gardeazabal, J. (2003). The economic costs of conflict: a case study of the Basque Country. American Economic Review, 93(1), 113-132.'),
    'DehejiaWahba1999': ('Dehejia et Wahba', '1999', 'https://doi.org/10.1080/01621459.1999.10473858',
                         'Dehejia, R. H. et Wahba, S. (1999). Causal effects in nonexperimental studies: reevaluating the evaluation of training programs. Journal of the American Statistical Association, 94(448), 1053-1062.'),
    'GelmanImbens2019': ('Gelman et Imbens', '2019', 'https://doi.org/10.1080/07350015.2017.1366909',
                         'Gelman, A. et Imbens, G. (2019). Why high-order polynomials should not be used in regression discontinuity designs. Journal of Business & Economic Statistics, 37(3), 447-456.'),
    'ImbensAngrist1994': ('Imbens et Angrist', '1994', 'https://doi.org/10.2307/2951620',
                          'Imbens, G. W. et Angrist, J. D. (1994). Identification and estimation of local average treatment effects. Econometrica, 62(2), 467-475.'),
    'ImbensLemieux2008': ('Imbens et Lemieux', '2008', 'https://doi.org/10.1016/j.jeconom.2007.05.001',
                          'Imbens, G. W. et Lemieux, T. (2008). Regression discontinuity designs: a guide to practice. Journal of Econometrics, 142(2), 615-635.'),
    'LaLonde1986': ('LaLonde', '1986', 'https://www.jstor.org/stable/1806062',
                    'LaLonde, R. J. (1986). Evaluating the econometric evaluations of training programs with experimental data. American Economic Review, 76(4), 604-620.'),
    'McCrary2008': ('McCrary', '2008', 'https://doi.org/10.1016/j.jeconom.2007.05.005',
                    'McCrary, J. (2008). Manipulation of the running variable in the regression discontinuity design: a density test. Journal of Econometrics, 142(2), 698-714.'),
    'RosenbaumRubin1983': ('Rosenbaum et Rubin', '1983', 'https://doi.org/10.1093/biomet/70.1.41',
                           'Rosenbaum, P. R. et Rubin, D. B. (1983). The central role of the propensity score in observational studies for causal effects. Biometrika, 70(1), 41-55.'),
    'Sargan1958': ('Sargan', '1958', 'https://doi.org/10.2307/1907619',
                   'Sargan, J. D. (1958). The estimation of economic relationships using instrumental variables. Econometrica, 26(3), 393-415.'),
    'StaigerStock1997': ('Staiger et Stock', '1997', 'https://doi.org/10.2307/2171753',
                         'Staiger, D. et Stock, J. H. (1997). Instrumental variables regression with weak instruments. Econometrica, 65(3), 557-586.'),
    'ThistlethwaiteCampbell1960': ('Thistlethwaite et Campbell', '1960', 'https://doi.org/10.1037/h0044319',
                                   'Thistlethwaite, D. L. et Campbell, D. T. (1960). Regression-discontinuity analysis: an alternative to the ex post facto experiment. Journal of Educational Psychology, 51(6), 309-317.'),
    # --- data mining : préparation des données, boosting, plus proches voisins ---
    'ChenGuestrin2016': ('Chen et Guestrin', '2016', 'https://doi.org/10.1145/2939672.2939785',
                         'Chen, T. et Guestrin, C. (2016). XGBoost: a scalable tree boosting system. Dans Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (p. 785-794). ACM.'),
    'CoverHart1967': ('Cover et Hart', '1967', 'https://doi.org/10.1109/TIT.1967.1053964',
                      'Cover, T. et Hart, P. (1967). Nearest neighbor pattern classification. IEEE Transactions on Information Theory, 13(1), 21-27.'),
    'FreundSchapire1997': ('Freund et Schapire', '1997', 'https://doi.org/10.1006/jcss.1997.1504',
                           'Freund, Y. et Schapire, R. E. (1997). A decision-theoretic generalization of on-line learning and an application to boosting. Journal of Computer and System Sciences, 55(1), 119-139.'),
    'Breiman2001': ('Breiman', '2001', 'https://doi.org/10.1023/A:1010933404324',
                    'Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32.'),
    'Goldstein2015': ('Goldstein, Kapelner, Bleich et Pitkin', '2015', 'https://doi.org/10.1080/10618600.2014.907095',
                      'Goldstein, A., Kapelner, A., Bleich, J. et Pitkin, E. (2015). Peeking inside the black box: visualizing statistical learning with plots of individual conditional expectation. Journal of Computational and Graphical Statistics, 24(1), 44-65.'),
    'Shapley1953': ('Shapley', '1953', 'https://doi.org/10.1515/9781400881970-018',
                    'Shapley, L. S. (1953). A value for n-person games. Dans H. W. Kuhn et A. W. Tucker (dir.), Contributions to the theory of games II (p. 307-317). Princeton University Press.'),
    'LundbergLee2017': ('Lundberg et Lee', '2017', 'https://arxiv.org/abs/1705.07874',
                        'Lundberg, S. M. et Lee, S.-I. (2017). A unified approach to interpreting model predictions. Advances in Neural Information Processing Systems (NeurIPS), 30.'),
    'Ribeiro2016': ('Ribeiro, Singh et Guestrin', '2016', 'https://doi.org/10.1145/2939672.2939778',
                    'Ribeiro, M. T., Singh, S. et Guestrin, C. (2016). « Why should I trust you? » Explaining the predictions of any classifier. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (p. 1135-1144).'),
    'Friedman2001': ('Friedman', '2001', 'https://doi.org/10.1214/aos/1013203451',
                     'Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. The Annals of Statistics, 29(5), 1189-1232.'),
    'Rubin1976': ('Rubin', '1976', 'https://doi.org/10.1093/biomet/63.3.581',
                  'Rubin, D. B. (1976). Inference and missing data. Biometrika, 63(3), 581-592.'),
    'Tukey1977': ('Tukey', '1977', None,
                  'Tukey, J. W. (1977). Exploratory data analysis. Addison-Wesley.'),
    # --- économétrie appliquée : données de panel et évaluation des politiques ---
    'BertrandDufloMullainathan2004': ('Bertrand, Duflo et Mullainathan', '2004', 'https://doi.org/10.1162/003355304772839588',
                                      'Bertrand, M., Duflo, E. et Mullainathan, S. (2004). How much should we trust differences-in-differences estimates? Quarterly Journal of Economics, 119(1), 249-275.'),
    'CallawaySantAnna2021': ('Callaway et Sant’Anna', '2021', 'https://doi.org/10.1016/j.jeconom.2020.12.001',
                             'Callaway, B. et Sant’Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. Journal of Econometrics, 225(2), 200-230.'),
    'CardKrueger1994': ('Card et Krueger', '1994', 'https://www.jstor.org/stable/2118030',
                        'Card, D. et Krueger, A. B. (1994). Minimum wages and employment: a case study of the fast-food industry in New Jersey and Pennsylvania. American Economic Review, 84(4), 772-793.'),
    'deChaisemartinDHaultfoeuille2020': ('de Chaisemartin et D’Haultfœuille', '2020', 'https://doi.org/10.1257/aer.20181169',
                                         'de Chaisemartin, C. et D’Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. American Economic Review, 110(9), 2964-2996.'),
    'GoodmanBacon2021': ('Goodman-Bacon', '2021', 'https://doi.org/10.1016/j.jeconom.2021.03.014',
                         'Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. Journal of Econometrics, 225(2), 254-277.'),
    'Ashenfelter1978': ('Ashenfelter', '1978', 'https://doi.org/10.2307/1924332',
                        'Ashenfelter, O. (1978). Estimating the effect of training programs on earnings. Review of Economics and Statistics, 60(1), 47-57.'),
    'AngristKrueger1991': ('Angrist et Krueger', '1991', 'https://doi.org/10.2307/2937954',
                           'Angrist, J. D. et Krueger, A. B. (1991). Does compulsory school attendance affect schooling and earnings? Quarterly Journal of Economics, 106(4), 979-1014.'),
    'AngristLavy1999': ('Angrist et Lavy', '1999', 'https://doi.org/10.1162/003355399556061',
                        'Angrist, J. D. et Lavy, V. (1999). Using Maimonides’ rule to estimate the effect of class size on scholastic achievement. Quarterly Journal of Economics, 114(2), 533-575.'),
    'BoundJaegerBaker1995': ('Bound, Jaeger et Baker', '1995', 'https://doi.org/10.1080/01621459.1995.10476536',
                             'Bound, J., Jaeger, D. A. et Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. Journal of the American Statistical Association, 90(430), 443-450.'),
    'CalonicoCattaneoTitiunik2014': ('Calonico, Cattaneo et Titiunik', '2014', 'https://doi.org/10.3982/ECTA11757',
                                     'Calonico, S., Cattaneo, M. D. et Titiunik, R. (2014). Robust nonparametric confidence intervals for regression-discontinuity designs. Econometrica, 82(6), 2295-2326.'),
    'Holland1986': ('Holland', '1986', 'https://doi.org/10.1080/01621459.1986.10478354',
                    'Holland, P. W. (1986). Statistics and causal inference. Journal of the American Statistical Association, 81(396), 945-960.'),
    'ImbensKalyanaraman2012': ('Imbens et Kalyanaraman', '2012', 'https://doi.org/10.1093/restud/rdr043',
                               'Imbens, G. et Kalyanaraman, K. (2012). Optimal bandwidth choice for the regression discontinuity estimator. Review of Economic Studies, 79(3), 933-959.'),
    'Lee2008': ('Lee', '2008', 'https://doi.org/10.1016/j.jeconom.2007.05.004',
                'Lee, D. S. (2008). Randomized experiments from non-random selection in U.S. House elections. Journal of Econometrics, 142(2), 675-697.'),
    'Moulton1990': ('Moulton', '1990', 'https://doi.org/10.2307/2109724',
                    'Moulton, B. R. (1990). An illustration of a pitfall in estimating the effects of aggregate variables on micro units. Review of Economics and Statistics, 72(2), 334-338.'),
    'Mundlak1978': ('Mundlak', '1978', 'https://doi.org/10.2307/1913646',
                    'Mundlak, Y. (1978). On the pooling of time series and cross section data. Econometrica, 46(1), 69-85.'),
    'Rubin1974': ('Rubin', '1974', 'https://doi.org/10.1037/h0037350',
                  'Rubin, D. B. (1974). Estimating causal effects of treatments in randomized and nonrandomized studies. Journal of Educational Psychology, 66(5), 688-701.'),
    'Ruhm1996': ('Ruhm', '1996', 'https://doi.org/10.1016/S0167-6296(96)00490-0',
                 'Ruhm, C. J. (1996). Alcohol policies and highway vehicle fatalities. Journal of Health Economics, 15(4), 435-454.'),
    'SunAbraham2021': ('Sun et Abraham', '2021', 'https://doi.org/10.1016/j.jeconom.2020.09.006',
                       'Sun, L. et Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. Journal of Econometrics, 225(2), 175-199.'),
    'Winer1991': ('Winer, Brown et Michels', '1991', None,
                  'Winer, B. J., Brown, D. R. et Michels, K. M. (1991). Statistical principles in experimental design (3e éd.). McGraw-Hill.'),
}

# références listées sur la page de présentation de chaque cours
COURS = {
    'econometrie': ['Belsley1980', 'BoxPierce1970', 'Breusch1978', 'BreuschPagan1979', 'BrownDurbinEvans1975', 'Card1999', 'Chow1960', 'Cook1977',
                    'Cohen1992', 'Durbin1970', 'DurbinWatson1950', 'FarrarGlauber1967', 'Godfrey1978',
                    'GoldfeldQuandt1965', 'Hausman1978', 'LjungBox1978', 'NeweyWest1987', 'Rubin1986', 'White1980',
                    'Bollerslev1986', 'BoxJenkins1970', 'DickeyFuller1979', 'Engle1982', 'EngleGranger1987', 'Granger1969',
                    'GrangerNewbold1974', 'Johansen1988', 'KPSS1992', 'MacKinnon2010', 'Phillips1986', 'SaidDickey1984',
                    'Sims1980', 'Wold1938', 'CameronTrivedi1986', 'CameronTrivedi1990', 'Efron1979', 'Fair1978',
                    'Gourieroux1984', 'Heckman1979', 'McDonaldMoffitt1980', 'KoenkerBassett1978', 'KoenkerBassett1982', 'Mroz1987', 'Tobin1958', 'KaplanMeier1958', 'Cox1972', 'Holt1957', 'Winters1960',
                    'JarqueBera1980', 'Ramsey1969', 'Tibshirani1996', 'Hansen1982', 'Sargan1958', 'McFadden1974', 'McCullagh1980'],
    'data-mining': ['Agrawal1993', 'ArthurVassilvitskii2007', 'HartiganWong1979', 'Johnson1967', 'KaufmanRousseeuw1990', 'Levene1960',
                    'Lloyd1982', 'MacQueen1967', 'Rousseeuw1987', 'Vapnik1995', 'Winer1991', 'ChenGuestrin2016', 'CoverHart1967',
                    'FreundSchapire1997', 'Friedman2001', 'Breiman2001', 'Goldstein2015', 'Shapley1953', 'LundbergLee2017', 'Ribeiro2016', 'Rubin1976', 'Tukey1977', 'Fisher1936', 'Tibshirani1996',
                    'ZouHastie2005', 'Ester1996'],
    'econometrie-appliquee': ['Bernard2004', 'BertrandDufloMullainathan2004', 'CallawaySantAnna2021', 'CardKrueger1994',
                              'deChaisemartinDHaultfoeuille2020', 'GoodmanBacon2021', 'Hausman1978', 'Krishna2008',
                              'Mundlak1978', 'Rubin1974', 'Ruhm1996', 'SunAbraham2021', 'Wahl2004',
                              'Abadie2010', 'AbadieGardeazabal2003', 'DehejiaWahba1999', 'GelmanImbens2019', 'ImbensAngrist1994',
                              'ImbensLemieux2008', 'LaLonde1986', 'McCrary2008', 'RosenbaumRubin1983', 'Sargan1958', 'StaigerStock1997',
                              'ThistlethwaiteCampbell1960', 'Ashenfelter1978', 'AngristKrueger1991', 'AngristLavy1999',
                              'BoundJaegerBaker1995', 'CalonicoCattaneoTitiunik2014', 'Holland1986', 'ImbensKalyanaraman2012',
                              'Lee2008', 'Moulton1990'],
}

_ET = r'(?:\s*\\&\{\}\s*|\s+et\s+|\s+and\s+)'
# (motif, remplacement en français, remplacement en anglais)
_APPELS = [
    # noms de tests formés sur ceux des auteurs : le nom est conservé, le lien porte sur « Nom-Nom (année) »
    (r'Durbin-Watson \(1950\)', r'\\citeforme{DurbinWatson1950}{Durbin-Watson}', None),
    (r'Box-Pierce \((?:1950|1970)\)', r'\\citeforme{BoxPierce1970}{Box-Pierce}', None),
    (r'Ljung-Box \(1978\)', r'\\citeforme{LjungBox1978}{Ljung-Box}', None),
    (r'Breusch-Godfrey \(1978\)', r'\\citeforme{Breusch1978,Godfrey1978}{Breusch-Godfrey}', None),
    (r'Breusch-Pagan \(1979\)', r'\\citeforme{BreuschPagan1979}{Breusch-Pagan}', None),
    (r'Goldfeld-Quandt \(1965\)', r'\\citeforme{GoldfeldQuandt1965}{Goldfeld-Quandt}', None),
    (r'Farrar-Glauber \(1967\)', r'\\citeforme{FarrarGlauber1967}{Farrar-Glauber}', None),
    # appels « Auteur et Auteur (année) »
    (r'Durbin' + _ET + r'Watson \(1950\)', r'\\citet{DurbinWatson1950}', None),
    (r'Box' + _ET + r'Pierce \((?:1950|1970)\)', r'\\citet{BoxPierce1970}', None),
    (r'Ljung' + _ET + r'Box \(1978\)', r'\\citet{LjungBox1978}', None),
    (r'Breusch' + _ET + r'Godfrey \(1978\)', r'\\citet{Breusch1978} et \\citet{Godfrey1978}',
     r'\\citet{Breusch1978} and \\citet{Godfrey1978}'),
    (r'Breusch' + _ET + r'Pagan \(1979\)', r'\\citet{BreuschPagan1979}', None),
    (r'Goldfeld' + _ET + r'Quandt \(1965\)', r'\\citet{GoldfeldQuandt1965}', None),
    (r'Farrar' + _ET + r'Glauber \(1967\)', r'\\citet{FarrarGlauber1967}', None),
    (r'(?:Belsley,?\s+)?Kuh,?' + _ET + r'Welsch \(1980\)', r'\\citet{Belsley1980}', None),
    (r'Newey' + _ET + r'West \(1987\)', r'\\citet{NeweyWest1987}', None),
    (r'Brown,\s+Durbin' + _ET + r'Evans \(1975\)', r'\\citet{BrownDurbinEvans1975}', None),
    (r'Winer,\s+(?:Michels,?' + _ET + r'Brown|Brown,?' + _ET + r'Michels) \(1991\)', r'\\citet{Winer1991}', None),
    # appels « Auteur (année) »
    (r'(?<![-\w])White \(1980\)', r'\\citet{White1980}', None),
    (r'(?<![-\w])Durbin \(1970\)', r'\\citet{Durbin1970}', None),
    (r'(?<![-\w])Chow \(1960\)', r'\\citet{Chow1960}', None),
    (r'(?<![-\w])Cohen \(1992\)', r'\\citet{Cohen1992}', None),
    (r'(?<![-\w])Rubin \(1986\)', r'\\citet{Rubin1986}', None),
    (r'(?<![-\w])Card \(1999\)', r'\\citet{Card1999}', None),
    (r'(?<![-\w])Hausman \(1978\)', r'\\citet{Hausman1978}', None),
    (r'(?<![-\w])Vapnik \(1995\)', r'\\citet{Vapnik1995}', None),
    (r'(?<![-\w])Levene \(1960\)', r'\\citet{Levene1960}', None),
    (r'(?<![-\w])Johnson \(1967\)', r'\\citet{Johnson1967}', None),
]

# passages laissés intacts : titres, codes, figures, liens, maths
_PROTEGE = re.compile(
    r'\\begin\{(lstlisting|verbatim|tikzpicture)\}.*?\\end\{\1\}'
    r'|\\(?:sub)*section\*?\{(?:[^{}]|\{[^{}]*\})*\}'
    r'|\\paragraph\*?\{(?:[^{}]|\{[^{}]*\})*\}'
    r'|\\href\{[^}]*\}\{(?:[^{}]|\{[^{}]*\})*\}'
    r'|\\(?:label|lien|texttt|url|ref|cite[a-z]*)\{[^}]*\}'
    r'|\$[^$]*\$|\\\(.*?\\\)|\\\[.*?\\\]', re.S)


# formes propres à la traduction anglaise (« the Durbin-Watson test (1950) »)
_APPELS_EN = [
    (r'(?<![-\w])Durbin-Watson test \(1950\)', r'\\citeforme{DurbinWatson1950}{Durbin-Watson test}'),
    (r'(?<![-\w])Box-Pierce test \((?:1950|1970)\)', r'\\citeforme{BoxPierce1970}{Box-Pierce test}'),
    (r'(?<![-\w])Ljung-Box test \(1978\)', r'\\citeforme{LjungBox1978}{Ljung-Box test}'),
    (r'(?<![-\w])Breusch-Godfrey test \(1978\)', r'\\citeforme{Breusch1978,Godfrey1978}{Breusch-Godfrey test}'),
    (r'(?<![-\w])Breusch-Pagan test \(1979\)', r'\\citeforme{BreuschPagan1979}{Breusch-Pagan test}'),
    (r'(?<![-\w])Goldfeld-Quandt test \(1965\)', r'\\citeforme{GoldfeldQuandt1965}{Goldfeld-Quandt test}'),
    (r'(?<![-\w])Farrar-Glauber test \(1967\)', r'\\citeforme{FarrarGlauber1967}{Farrar-Glauber test}'),
    (r'(?<![-\w])Durbin test \(1970\)', r'\\citeforme{Durbin1970}{Durbin test}'),
    (r'(?<![-\w])Chow test \(1960\)', r'\\citeforme{Chow1960}{Chow test}'),
    (r'(?<![-\w])White test \(1980\)', r'\\citeforme{White1980}{White test}'),
    (r'(?<![-\w])Hausman test \(1978\)', r'\\citeforme{Hausman1978}{Hausman test}'),
]


def _appels(seg, lang):
    if lang == 'en':
        for motif, en in _APPELS_EN:
            seg = re.sub(motif, en, seg)
    for motif, fr, en in _APPELS:
        seg = re.sub(motif, en if (lang == 'en' and en) else fr, seg)
    return seg


def traiter(texte, lang='fr'):
    """Appels bibliographiques du texte -> \\citet / \\citeforme (hors titres, codes, liens et maths)."""
    out, i = [], 0
    for m in _PROTEGE.finditer(texte):
        out.append(_appels(texte[i:m.start()], lang))
        out.append(m.group(0))
        i = m.end()
    out.append(_appels(texte[i:], lang))
    return ''.join(out)
